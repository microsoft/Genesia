import json
from dataclasses import dataclass

from test_workflow import task_fixture

from genesia.agents import PersonaAgent
from genesia.api import run
from genesia.harness import ContextPolicy, HarnessEvent
from genesia.runtime import (
    BudgetLedger,
    ChatTurnResult,
    EvidenceStore,
    OpenAICompatibleGateway,
    ToolCall,
    canonical,
)
from genesia.schemas import (
    Action,
    BudgetSpec,
    EnvironmentSpec,
    Episode,
    ExecutionResult,
    ModelSpec,
    Observation,
    Persona,
    SessionIntent,
    Target,
)


class FakeInteractiveEnv:
    def __init__(self, store: EvidenceStore, *, can_advance_steps: set[int] | None = None):
        self.store = store
        self.can_advance_steps = can_advance_steps or set()
        self.step = 0
        self.handoff_index = 0
        self.actions: list[Action] = []
        self.closed = False

    @property
    def can_go_back(self):
        return self.step > 1

    @property
    def can_advance(self):
        return self.step in self.can_advance_steps and self.handoff_index == 0

    def observe(self) -> Observation:
        self.step += 1
        clean_ref = self.store.put(f"clean-frame-{self.step}".encode(), "frame", ".jpg")
        annotated_ref = self.store.put(f"annotated-frame-{self.step}".encode(), "annotated_frame", ".jpg")
        self._last_annotated = annotated_ref
        obs = Observation(
            id=f"o{self.step}",
            mode="live",
            url=f"http://127.0.0.1:5173/step-{self.step}",
            text=f"Visible text for screen {self.step}",
            scroll={"top": 0, "max": 400, "can_scroll_up": False, "can_scroll_down": True},
            image_refs=[clean_ref],
            targets=[
                Target(
                    id="pp-1",
                    name=f"Action {self.step}",
                    description=f"Trigger step {self.step}",
                    fingerprint={"tag": "button", "data-testid": f"btn-{self.step}"},
                    actions=["click", "right_click"],
                )
            ],
        )
        obs.evidence_refs = [clean_ref, self.store.json(obs, "observation")]
        self._last_obs_id = obs.id
        return obs

    def model_image_refs(self, observation: Observation) -> list[str]:
        if observation.id == self._last_obs_id:
            return [self._last_annotated]
        return list(observation.image_refs)

    def act(self, action: Action) -> ExecutionResult:
        self.actions.append(action)
        if action.action == "advance":
            self.handoff_index += 1
        return ExecutionResult(success=True, message=f"{action.action} executed")

    def close(self):
        self.closed = True


@dataclass
class RecordingChatGateway:
    scripted_turns: list[ChatTurnResult]

    def __post_init__(self):
        self.recorded_requests: list[dict] = []
        self.complete_calls: list[str] = []
        self._index = 0

    def complete(self, purpose, payload, schema, **kwargs):
        self.complete_calls.append(purpose)
        if purpose == "persona_intent":
            return schema.model_validate(
                SessionIntent(
                    goal="Explore the workspace naturally",
                    preferences="Clear actions",
                    completion_standard="Enough hands-on context",
                ).model_dump()
            )
        raise AssertionError(f"Unexpected complete purpose: {purpose}")

    def chat_turn(
        self, purpose, messages, *, tools=None, tool_choice=None, parallel_tool_calls=None, max_tokens=None
    ):
        self.recorded_requests.append(
            {
                "purpose": purpose,
                "messages": json.loads(json.dumps(messages)),
                "tools": json.loads(json.dumps(tools)),
                "tool_choice": tool_choice,
                "parallel_tool_calls": parallel_tool_calls,
            }
        )
        reply = self.scripted_turns[self._index]
        self._index += 1
        return reply


def test_harness_preserves_immutable_cache_prefix_and_sliding_image_window(tmp_path):
    store = EvidenceStore(tmp_path / "run")
    budget = BudgetLedger(BudgetSpec())
    env = FakeInteractiveEnv(store)
    episode = Episode(
        session_id="sess-1",
        persona=Persona(id="p1", profile={"name": "Alex", "role": "Product manager"}),
        goal="Try the synthetic workspace",
        mode="live",
        candidate_labels=["Design A", "Design B"],
    )
    gateway = RecordingChatGateway(
        [
            ChatTurnResult(
                content="",
                tool_calls=[
                    ToolCall(id="c1", name="click", arguments={"target_id": "pp-1", "intent": "Open 1"})
                ],
            ),
            ChatTurnResult(
                content="",
                tool_calls=[
                    ToolCall(id="c2", name="click", arguments={"target_id": "pp-1", "intent": "Open 2"})
                ],
            ),
            ChatTurnResult(
                content="",
                tool_calls=[
                    ToolCall(id="c3", name="click", arguments={"target_id": "pp-1", "intent": "Open 3"})
                ],
            ),
            ChatTurnResult(
                content="",
                tool_calls=[
                    ToolCall(
                        id="c4",
                        name="stop",
                        arguments={"outcome": "completed", "intent": "Done exploring"},
                    )
                ],
            ),
        ]
    )
    events: list[HarnessEvent] = []
    agent = PersonaAgent(
        episode,
        gateway,
        store,
        budget,
        context_policy=ContextPolicy(max_active_images=3, keep_recent_images=2),
        observers=[events.append],
    )
    agent.experience(env, max_steps=6)

    assert env.closed
    assert episode.outcome == "completed"
    assert len(episode.steps) == 4
    assert len(gateway.recorded_requests) == 4

    # Prefix messages[0], messages[1], and tools must be byte-identical across every turn for prompt caching.
    first_prefix = canonical(
        {
            "prefix": gateway.recorded_requests[0]["messages"][:2],
            "tools": gateway.recorded_requests[0]["tools"],
        },
        compact=True,
    )
    for request in gateway.recorded_requests[1:]:
        assert (
            canonical({"prefix": request["messages"][:2], "tools": request["tools"]}, compact=True)
            == first_prefix
        )

    # Turns 1..3 are strictly append-only (turn 2 prefix equals full turn 1 messages; turn 3 prefix equals full turn 2).
    assert (
        gateway.recorded_requests[1]["messages"][: len(gateway.recorded_requests[0]["messages"])]
        == (gateway.recorded_requests[0]["messages"])
    )
    assert (
        gateway.recorded_requests[2]["messages"][: len(gateway.recorded_requests[1]["messages"])]
        == (gateway.recorded_requests[1]["messages"])
    )

    # Fingerprints stay out of LLM prompts while annotated frames are sent to the model.
    turn1_obs = gateway.recorded_requests[0]["messages"][2]
    assert "data-testid" not in json.dumps(turn1_obs)
    image_refs_turn1 = [
        part["ref"]
        for part in turn1_obs["content"]
        if isinstance(part, dict) and part.get("type") == "evidence_image"
    ]
    assert len(image_refs_turn1) == 1
    assert store.refs[image_refs_turn1[0]].kind == "annotated_frame"
    assert store.refs[episode.steps[0].observation.image_refs[0]].kind == "frame"

    # Turn 4 exceeds max_active_images=3 and compacts in one batch to keep_recent_images=2.
    turn4_images = [
        part["ref"]
        for message in gateway.recorded_requests[3]["messages"]
        if isinstance(message.get("content"), list)
        for part in message["content"]
        if isinstance(part, dict) and part.get("type") == "evidence_image"
    ]
    assert len(turn4_images) == 2
    assert any(event.kind == "context_compacted" for event in events)
    assert any(event.kind == "llm_end" for event in events)
    assert any(event.kind == "step_recorded" for event in events)


def test_harness_guardrail_self_corrects_and_replies_to_extra_tool_calls(tmp_path):
    store = EvidenceStore(tmp_path / "run")
    budget = BudgetLedger(BudgetSpec())
    env = FakeInteractiveEnv(store)
    episode = Episode(
        session_id="sess-2",
        persona=Persona(id="p2", profile={"name": "Sam"}),
        goal="Try the workspace",
        mode="live",
    )
    gateway = RecordingChatGateway(
        [
            # First call targets missing pp-99; guardrail should return an error tool message and retry.
            ChatTurnResult(
                content="",
                tool_calls=[
                    ToolCall(
                        id="bad1", name="click", arguments={"target_id": "pp-99", "intent": "Wrong target"}
                    )
                ],
            ),
            # Second call returns two parallel calls; only the first executes, second gets a skipped tool reply.
            ChatTurnResult(
                content="",
                tool_calls=[
                    ToolCall(
                        id="ok1", name="click", arguments={"target_id": "pp-1", "intent": "Valid click"}
                    ),
                    ToolCall(
                        id="extra1", name="scroll", arguments={"value": "down", "intent": "Extra scroll"}
                    ),
                ],
            ),
            ChatTurnResult(
                content="",
                tool_calls=[
                    ToolCall(
                        id="done1", name="stop", arguments={"outcome": "completed", "intent": "Finished"}
                    )
                ],
            ),
        ]
    )
    agent = PersonaAgent(episode, gateway, store, budget)
    agent.experience(env, max_steps=5)

    assert episode.outcome == "completed"
    assert [step.action.action for step in episode.steps] == ["click", "stop"]
    assert len(env.actions) == 1

    # Verify every emitted tool_call_id received a matching role="tool" message in the subsequent turn.
    final_messages = gateway.recorded_requests[-1]["messages"]
    tool_reply_ids = [msg["tool_call_id"] for msg in final_messages if msg.get("role") == "tool"]
    assert tool_reply_ids == ["bad1", "ok1", "extra1"]


def test_gateway_chat_turn_materializes_images_records_cached_tokens_and_reasoning_effort(
    tmp_path, monkeypatch
):
    store = EvidenceStore(tmp_path / "run")
    img_ref = store.put(b"\xff\xd8\xff\xe0fake-jpeg-bytes", "annotated_frame", ".jpg")
    budget = BudgetLedger(BudgetSpec())
    config = ModelSpec(
        base_url="http://127.0.0.1:8000/v1",
        api_key_env=None,
        model="fast-model",
        reasoning_effort="low",
    )
    gateway = OpenAICompatibleGateway(config, store, budget)
    captured = {}

    class FakeHTTPResponse:
        status_code = 200

        def json(self):
            return {
                "choices": [
                    {
                        "message": {
                            "content": None,
                            "tool_calls": [
                                {
                                    "id": "call_1",
                                    "type": "function",
                                    "function": {
                                        "name": "click",
                                        "arguments": json.dumps(
                                            {"target_id": "pp-1", "intent": "Inspect pricing"}
                                        ),
                                    },
                                }
                            ],
                        }
                    }
                ],
                "usage": {
                    "prompt_tokens": 1200,
                    "completion_tokens": 45,
                    "total_tokens": 1245,
                    "prompt_tokens_details": {"cached_tokens": 900},
                },
            }

    def fake_post(*args, **kwargs):
        captured.update(kwargs["json"])
        return FakeHTTPResponse()

    monkeypatch.setattr(gateway.http, "post", fake_post)
    try:
        result = gateway.chat_turn(
            "persona_action",
            [
                {"role": "system", "content": "Stay in character."},
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": "Observe screen"},
                        {"type": "evidence_image", "ref": img_ref},
                    ],
                },
            ],
            tools=[{"type": "function", "function": {"name": "click", "parameters": {"type": "object"}}}],
            tool_choice="required",
            parallel_tool_calls=False,
        )
    finally:
        gateway.close()

    assert captured["reasoning_effort"] == "low"
    assert captured["tool_choice"] == "required"
    assert captured["parallel_tool_calls"] is False
    image_part = captured["messages"][1]["content"][1]
    assert image_part["type"] == "image_url"
    assert image_part["image_url"]["url"].startswith("data:image/jpeg;base64,")
    assert result.tool_calls[0].name == "click"
    assert result.tool_calls[0].arguments == {"target_id": "pp-1", "intent": "Inspect pricing"}
    assert result.usage["cached_tokens"] == 900
    assert budget.summary()["cached_tokens"] == 900
    assert budget.summary()["prompt_tokens"] == 1200
    assert budget.summary()["completion_tokens"] == 45


def test_task_action_model_routes_experience_and_main_model_separately(tmp_path, monkeypatch):
    task = task_fixture(tmp_path)
    task.cohort.size = 1
    task.study.min_personas = 1
    task.methods = [task.methods[0]]
    task.environment = EnvironmentSpec(mode="live", start_url="http://127.0.0.1:5173/", max_steps=3)
    task.permissions.send_screenshots = True
    task.model = ModelSpec(
        base_url="http://127.0.0.1:8000/v1",
        api_key_env=None,
        model="strong-model",
        reasoning_effort="high",
    )
    task.action_model = ModelSpec(
        base_url="http://127.0.0.1:8000/v1",
        api_key_env=None,
        model="fast-action-model",
        reasoning_effort="low",
    )

    seen_models: list[tuple[str, str | None, bool]] = []

    class CatalogResponse:
        status_code = 200

        def json(self):
            return {"data": [{"id": "strong-model"}, {"id": "fast-action-model"}]}

    class ChatResponse:
        status_code = 200

        def __init__(self, payload):
            self._payload = payload

        def json(self):
            return self._payload

    def fake_get(self, url, **kwargs):
        return CatalogResponse()

    def fake_post(self, url, **kwargs):
        body = kwargs["json"]
        has_tools = "tools" in body
        seen_models.append((body["model"], body.get("reasoning_effort"), has_tools))
        if has_tools:
            return ChatResponse(
                {
                    "choices": [
                        {
                            "message": {
                                "content": None,
                                "tool_calls": [
                                    {
                                        "id": "stop_1",
                                        "type": "function",
                                        "function": {
                                            "name": "stop",
                                            "arguments": json.dumps(
                                                {"outcome": "completed", "intent": "Enough context"}
                                            ),
                                        },
                                    }
                                ],
                            }
                        }
                    ],
                    "usage": {
                        "prompt_tokens": 500,
                        "completion_tokens": 20,
                        "total_tokens": 520,
                        "prompt_tokens_details": {"cached_tokens": 300},
                    },
                }
            )
        first_content = body["messages"][0]["content"]
        user_text = first_content if isinstance(first_content, str) else first_content[0]["text"]
        if "PURPOSE: persona_intent" in user_text:
            reply = json.dumps({"goal": "Explore", "preferences": "Clear", "completion_standard": "Done"})
        elif "PURPOSE: persona_research" in user_text:
            reply = json.dumps({"answers": [{"question_id": "q1", "value": "Clear"}]})
        else:
            raise AssertionError(f"Unexpected non-tool prompt: {user_text[:120]}")
        return ChatResponse({"choices": [{"message": {"content": reply}}], "usage": {"total_tokens": 50}})

    monkeypatch.setattr("requests.Session.get", fake_get)
    monkeypatch.setattr("requests.Session.post", fake_post)

    result = run(
        task,
        environment_factory=lambda spec, store, owner: FakeInteractiveEnv(store),
        research_only=True,
    )
    assert result.status == "completed"
    # Intent and research use strong-model (no tools); action turn uses fast-action-model with tools.
    assert ("strong-model", "high", False) in seen_models
    assert ("fast-action-model", "low", True) in seen_models
    assert result.metrics["budget"]["cached_tokens"] == 300


def test_evidence_store_wal_avoids_rewriting_index_until_flush(tmp_path):
    store = EvidenceStore(tmp_path / "run")
    ref1 = store.put(b"first", "frame", ".jpg")
    ref2 = store.put(b"second", "frame", ".jpg")
    assert (tmp_path / "run" / "evidence.jsonl").is_file()
    assert not (tmp_path / "run" / "evidence.json").exists()

    # Reopening before flush replays the WAL without losing any artifact.
    reopened = EvidenceStore(tmp_path / "run")
    assert set(reopened.refs) == {ref1, ref2}
    assert reopened.verify() == {"valid": True, "artifacts": 2, "errors": []}
    assert (tmp_path / "run" / "evidence.json").is_file()
    assert not (tmp_path / "run" / "evidence.jsonl").exists()


def test_complete_splits_shared_static_prefix_into_system_message(tmp_path, monkeypatch):
    store = EvidenceStore(tmp_path / "run")
    budget = BudgetLedger(BudgetSpec())
    gateway = OpenAICompatibleGateway(
        ModelSpec(base_url="http://127.0.0.1:8000/v1", api_key_env=None, model="fixture"),
        store,
        budget,
    )
    sent_messages: list[list[dict]] = []

    class Reply:
        status_code = 200

        def json(self):
            return {
                "choices": [
                    {
                        "message": {
                            "content": json.dumps(
                                {"goal": "Explore", "preferences": "Clear", "completion_standard": "Done"}
                            )
                        }
                    }
                ],
                "usage": {"total_tokens": 20},
            }

    def fake_post(*args, **kwargs):
        sent_messages.append(kwargs["json"]["messages"])
        return Reply()

    monkeypatch.setattr(gateway.http, "post", fake_post)
    try:
        for person_id in ("p1", "p2"):
            gateway.complete(
                "persona_intent",
                {
                    "persona": {"id": person_id, "profile": {"name": person_id}},
                    "goal": "Evaluate shared product brief",
                    "persona_role_policy": "Stay in character.",
                    "instruction": "Establish brief intent.",
                },
                SessionIntent,
            )
    finally:
        gateway.close()

    assert len(sent_messages) == 2
    assert sent_messages[0][0]["role"] == "system"
    assert sent_messages[1][0]["role"] == "system"
    # Identical system prefix across cohort members enables prompt caching.
    assert sent_messages[0][0]["content"] == sent_messages[1][0]["content"]
    assert "p1" not in sent_messages[0][0]["content"]
    assert "p1" in sent_messages[0][1]["content"][0]["text"]
    assert "p2" in sent_messages[1][1]["content"][0]["text"]


def test_construct_cards_parallelizes_with_forkable_gateway_and_preserves_order(tmp_path):
    from genesia.cards import construct_cards

    store = EvidenceStore(tmp_path / "run")
    sources = []
    for idx in range(4):
        ref = store.put(f"frame-{idx}".encode(), "source_image", ".jpg")
        sources.append({"id": ref, "kind": "image", "name": f"screen-{idx}.jpg", "text": ""})

    class ForkableGateway:
        def __init__(self, forks):
            self.forks = forks

        def fork(self):
            self.forks.append(1)
            return ForkableGateway(self.forks)

        def close(self):
            pass

        def complete(self, purpose, payload, schema, **kwargs):
            name = payload["source"]["name"]
            return schema.model_validate(
                {"title": f"Title {name}", "description": f"Desc {name}", "controls": []}
            )

    forks: list[int] = []
    cards = construct_cards(sources, ForkableGateway(forks), store, max_workers=3)
    assert len(forks) == 4
    assert [card.id for card in cards] == ["card-001", "card-002", "card-003", "card-004"]
    assert [card.title for card in cards] == [f"Title screen-{idx}.jpg" for idx in range(4)]
