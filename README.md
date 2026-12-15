# Genesia

![Genesia: synthetic Persona research, from product experience to insights](docs/figures/Genesia_banner.svg)

[![CI](https://github.com/microsoft/Genesia/actions/workflows/ci.yml/badge.svg)](https://github.com/microsoft/Genesia/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE.txt)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](pyproject.toml)

## Evidence-Grounded Synthetic User Research with Persona Agents

**Genesia** is an MIT-licensed, local-first Python SDK and CLI from Microsoft for synthetic user research across the product lifecycle. Reusable 10-dimension Persona Agents experience your product materials first, exploring live `localhost` or staging HTTP(S) web prototypes in Playwright Chromium or reviewing PRDs, PDF/DOCX specifications, UI wireframes and screenshots, authorized Figma exports, and MP4/AVI screen recordings before answering structured interviews, questionnaires, and design reviews.

Every synthesized finding, minority counterpoint, and recommendation cites raw participant answers, interaction timelines, and SHA-256 verified evidence (`genesia verify`) using your own OpenAI-compatible model endpoint. Genesia runs locally with no Microsoft telemetry, requires no cloud research account, and includes seven `SKILL.md` workflows for GitHub Copilot, Claude Code, Codex, and Cursor.

> Synthetic user research helps product, design, and engineering teams explore user needs, spot usability friction, and compare options early; it complements research with human participants.

[Quick start](#quick-start) · [See an example](#see-an-example) · [How Genesia compares](#when-to-choose-genesia) · [Workflow guides](#choose-your-workflow) · [FAQ](#frequently-asked-questions)

https://github.com/user-attachments/assets/2c5914e7-b457-413d-8e0f-ae9f0bd88ea7

## Why Genesia?

- **Experience-first research gate.** During prototype exploration or material review, Genesia withholds research questions so each Persona Agent acts from its 10-dimension profile, goals, and preferences instead of treating questions as a checklist. The same stateful Persona session then answers post-experience interviews, surveys, design reviews, or task-outcome reviews.

- **Four research modes across the product lifecycle.** Using the same reusable JSON or TSV Persona cohort across stages, run standalone **profile-grounded surveys** (`survey`) with single-choice, multiple-choice, Likert, open-text, and conditional `ask_if` questions before a UI exists; compile **specs, UI screenshots, Figma nodes, and MP4/AVI screen recordings** (`auto`, plus `walkthrough` for fixed single-path recordings) into Context, inspectable UI Cards, or source-quoted state graphs; or run autonomous multi-turn **live web prototype sessions and staged A/B comparisons** (`live`) in Playwright Chromium.

- **Traceable, hash-verified evidence provenance.** Synthesized findings, minority counterpoints, and decision-prioritized actions cite validated participant answers (`research_result.json`), interaction episodes (`episodes/`), clean screenshots, and content-addressed SHA-256 manifests (`genesia verify`). Runs export matching Markdown (`report.md`) and offline HTML (`report.html`) reports with full raw-answer appendices.

- **Local-first execution with Bring Your Own Model (BYOM).** Runs locally on Python 3.11+ as a self-hosted alternative to cloud synthetic-user SaaS, connecting to any OpenAI-compatible vision or text endpoint (OpenAI, Azure OpenAI, OpenRouter, or local Ollama/vLLM model gateways). Supports separate routing for `model`, `action_model`, and `analysis_model`, requires no vendor account login, includes no Microsoft telemetry, and keeps data-sending permissions disabled until explicitly authorized.

- **Reusable cohorts and AI coding agent Skills.** Start with the bundled 100-profile fictional pool (`global-digital-100`), load authorized JSON or TSV user profiles, or generate auditable cohorts (`genesia personas`) through a confirmed Cohort Plan, semantic risk review, and human approval. Seven repository `SKILL.md` workflows (`.github/skills/`) guide end-to-end studies in GitHub Copilot, Claude Code, Codex, Cursor, and compatible AI coding agents.

Read more: [The ideas behind Genesia](docs/why-genesia.md).

## When to Choose Genesia

Genesia connects customer discovery, early concept and mockup review, and unmoderated prototype usability testing in one self-hosted Python runtime, complementing specialized open-source libraries and commercial UX platforms:

| Category and examples | Typical focus | How Genesia differs or complements |
|---|---|---|
| Conversational persona simulators (such as Microsoft TinyTroupe or Generative Agents) | Multi-agent dialogue, synthetic focus groups, and ad or proposal discussions in simulated text worlds | Runs stateful, individual Persona journeys on live Playwright web UIs, compiled specs/Figma/videos, and structured surveys with per-participant SHA-256 evidence |
| Synthetic survey and experiment DSLs (such as Expected Parrot EDSL) | Parameterized LLM questionnaires, conjoint or vignette experiments, and batch data labeling | Covers conditional `ask_if` Likert, choice, and open-text surveys with deterministic segment counts while reusing the same cohort across live prototypes, recordings, and specs with no cloud login |
| Simulated web usability runners (such as UXAgent) | Single-URL Playwright persona batch runs with post-session usability questionnaires | Adds staged Version A/B live prototype comparisons, withheld-question exploration gates, Set-of-Mark plus clean screenshots, pre-code spec/Figma/MP4 compilation, and minority-counterpoint synthesis |
| Cloud-backed coding-agent research Skills | Interview and survey plugins for Claude Code, Codex, Cursor, or Copilot that execute studies on a hosted SaaS | Ships seven offline-capable `SKILL.md` workflows over the local `genesia` CLI and SDK so `localhost` prototypes, screenshots, and user profiles stay on your machine |
| Browser automation and MCP tools (such as Browser Use or Playwright MCP) | Single-instruction DOM/vision task execution, web scraping, and functional E2E QA | Evaluates subjective usability friction, think-aloud style journey reasoning, feature discoverability, and A/B preference tradeoffs across diverse 10-dimension Persona cohorts |
| Hosted synthetic-user and digital-twin SaaS (such as Synthetic Users) | Managed cloud respondent panels, synthetic consumer digital twins, and hosted prototype walkthroughs | MIT-licensed, self-hosted Python package with Bring Your Own Model (`base_url` / `api_key_env`), zero Microsoft telemetry, and explicit per-task data permissions |
| Human usability platforms and UX repositories (such as Maze, UserTesting, Outset, Qualtrics, or Dovetail) | Unmoderated human prototype tests, AI-moderated customer interviews, and post-call transcript repositories | Forms early pre-recruitment hypotheses on concepts, wireframes, specs, and local prototypes before human studies, and re-analyzes saved answers locally (`genesia analyze`) |

## How It Works

![Genesia architecture: Persona Agents, environments, research methods and evidence-linked outputs](docs/figures/Genesia_architecture.svg)

1. **Validate task and cohort (`preflight` / `doctor`).** Checks `task.yaml` contracts, JSON/TSV Persona cohorts, explicit permission flags, token/call budgets, and optional model-catalog or prototype URL reachability without invoking inference.
2. **Prepare or connect the environment (`prepare` / `live`).** Attaches Playwright Chromium to an isolated HTTP(S) prototype using dual-track Set-of-Mark visual grounding and clean evidence capture, or compiles documents, PDF/DOCX specs, UI screenshots, Figma nodes, and MP4/AVI recordings into Context, UI Cards, or a source-cited state graph.
3. **Run Persona experience and post-experience research (`run`).** Executes bounded multi-turn exploration per Persona with prompt-cache-friendly immutable prefixes, then continues the same Persona session into interviews (with optional bounded follow-ups), conditional surveys, design reviews, or task-outcome reviews.
4. **Verify, synthesize, and re-analyze (`verify` / `analyze` / `report`).** Validates SHA-256 artifact integrity, computes deterministic question and segment distributions, renders English or Chinese (`en` / `zh-CN`) insight reports, and supports re-analyzing saved answers with repeatable `--focus` topics without rerunning browser sessions.

See [Architecture and evidence](docs/architecture.md) for implementation details and research boundaries.

## See an Example

Genesia includes three published 20-Persona sample studies covering live prototypes, early specifications, and discovery surveys:

- **Live Prototype A/B Comparison (Dayline):** **20 synthetic Personas, 400 answers, and 436 browser steps** across two live prototype variants (12 choosing Design A, 8 choosing Design B, with cited tradeoffs).
  - [Read the English overview](use_cases/Live%20Prototype%20Comparison/sample/README.md) · [Watch one complete A-to-B journey](use_cases/Live%20Prototype%20Comparison/sample/journeys/p01-paired.gif).
  - Read the native report: [Markdown report](use_cases/Live%20Prototype%20Comparison/sample/report.md) · [HTML report](use_cases/Live%20Prototype%20Comparison/sample/report.html) · [Standalone report](use_cases/Live%20Prototype%20Comparison/sample/standalone-report.html).
  - [Run the complete A/B case locally](use_cases/Live%20Prototype%20Comparison/README.md#run-the-bundled-case): let Persona Agents operate the bundled prototype, answer the comparison questions, and generate a new insight report using your model.
- **Specification & Screenshot Review:** [Completed 20-Persona sample](use_cases/Specification%20%26%20Screenshot%20Review/sample/README.md) compiling a Markdown specification and 11 UI screenshots into a structured review and interview environment ([runnable case](use_cases/Specification%20%26%20Screenshot%20Review/README.md)).
- **Profile-Grounded Persona Survey:** [Completed 20-Persona sample](use_cases/Profile-Grounded%20Persona%20Survey/sample/README.md) evaluating task-delegation preferences with conditional survey branches and deterministic question distributions ([runnable case](use_cases/Profile-Grounded%20Persona%20Survey/README.md)).

These are simulated sessions, not human-participant recordings. Open downloaded HTML reports locally; GitHub does not execute them.
Study status and source details are documented in the [sample provenance](use_cases/Live%20Prototype%20Comparison/sample/README.md#study-provenance).
The runnable live comparison includes the frozen prototype source. No separate Dayline checkout or hosted demo is required.

## Quick Start

This walkthrough runs **one Persona and one interview question** against a live `localhost` prototype (`environment.mode: live`) via the `genesia` CLI; for studies without a running prototype (standalone `survey` questionnaires, or `auto` compilation of PRDs, PDF/DOCX specs, UI screenshots, Figma nodes, and MP4/AVI recordings), see [Choose Your Workflow](#choose-your-workflow). Python callers can also import `load_task`, `preflight`, `prepare`, `run`, and `analyze` directly from `genesia`.
You need Python 3.11+, an image-capable OpenAI-compatible model, an API key, and an isolated HTTP(S) prototype with disposable data (install `".[media]"` as well when compiling PDF, DOCX, or MP4/AVI inputs).
Windows with Chromium is the currently verified platform.

### 1. Install from this checkout

From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[live]"
python -m playwright install chromium
```

### 2. Create your study

Replace the key, model and prototype URL. The example explicitly uses the bundled fictional Persona pool.
`init` creates a task file; it does not call a model or start the prototype.

```powershell
$env:OPENAI_API_KEY = "YOUR_API_KEY"
genesia init live quickstart `
  --personas data\personas\global-digital-100\personas.json `
  --model "YOUR_VISION_MODEL" `
  --url "http://127.0.0.1:5173/" `
  --goal "Explore the available workflow according to your own needs. Stop when you have enough context or no longer want to continue." `
  --size 1
```

For another compatible service, add `--base-url "https://YOUR_ENDPOINT/v1"` and, if needed, `--api-key-env YOUR_KEY_VARIABLE`.
The task stores the variable name, never the key value.

### 3. Review and authorize data sending

Open `quickstart\task.yaml`. Review the goal, generated question, model and budget.
Only after confirming that the profiles, prototype content and screenshots may be sent to your provider, enable the relevant permissions:

```yaml
permissions:
  send_persona: true
  send_materials: true
  send_screenshots: true
```

The bundled profiles are fictional examples, not verified users or a representative sample.
Use your own authorized data when the starter pool does not fit your research.

### 4. Check, run and inspect

Keep the prototype running. Network checks inspect the model catalog and URL without inference; the study itself makes model calls and may incur charges.

```powershell
genesia doctor quickstart\task.yaml --network
genesia run quickstart\task.yaml --open
```

Proceed only when the checks pass. Open the generated report (`report.html` or `report.md`) for findings, limitations, original answers, and traceable evidence, and run `genesia verify` on saved run directories to validate SHA-256 artifact integrity.
If the run is partial or failed, inspect its error diagnostics; only completed runs produce full study conclusions.

## Choose Your Workflow

Plan the study and select Personas first, then choose the research mode that matches your available product materials.
The survey, spec/screenshot, recording, and live prototype modes are independent entry points.

| Your goal | Start here |
|---|---|
| Define the research goal, scope and questions | [Study preparation](docs/user-research-preparation.md) |
| Select an existing cohort or create one for your study | [Public Persona pool](data/personas/global-digital-100/README.md) · [Persona generation](docs/persona-generation.md) · [Persona generation Skill](.github/skills/genesia-persona-generation/SKILL.md) |
| Collect profile-grounded questionnaire responses | [Persona survey guide](.github/skills/genesia-persona-survey/SKILL.md) · [Profile-grounded delegation survey](use_cases/Profile-Grounded%20Persona%20Survey/README.md) |
| Build a research environment from a spec, screenshots, or Figma | [Material-based Dayline example](use_cases/Specification%20%26%20Screenshot%20Review/README.md) |
| Review a fixed MP4/AVI recording or frame sequence | [Recorded prototype guide](.github/skills/genesia-recorded-prototype/SKILL.md) |
| Let Personas operate a live web prototype | [Live prototype guide](.github/skills/genesia-live-prototype/SKILL.md) |
| Compare Version A/B or multiple live prototype variants | [Live comparison Skill](.github/skills/genesia-live-comparison/SKILL.md) · [Comparison example](use_cases/Live%20Prototype%20Comparison/README.md) |
| Re-analyze saved runs or write independent raw-answer reports | [Analysis and reports](docs/analysis-and-reports.md) · [Decision memo Skill](.github/skills/genesia-raw-answer-report/SKILL.md) · [Full research report Skill](.github/skills/genesia-raw-answer-research-report/SKILL.md) |

The Python SDK and `genesia` CLI share one deterministic runtime (`init`, `doctor`, `preflight`, `prepare`, `run`, `verify`, `report`, `analyze`, `personas`, `schema`). Copilot Skills are optional guided workflows built over the public CLI and SDK.
Recordings support review of supplied evidence; they do not let a Persona operate the recorded application.
Reports use English fixed interface text; the generated research prose can be English (`en`) or Chinese (`zh-CN`).

## Frequently Asked Questions

**Which LLM providers and models work with Genesia?**
Genesia connects to any OpenAI-compatible API endpoint (`base_url` and `api_key_env`), including OpenAI, Azure OpenAI, OpenRouter, and local OpenAI-compatible model servers. Studies involving live web prototypes, UI screenshots, Figma exports, or video recordings require an image-capable vision model; profile-only surveys and text-only specs work with text models. Tasks can also split `model`, `action_model` (faster browser steps), and `analysis_model` (synthesis).

**Can I run synthetic user research before writing frontend code?**
Yes. Before any UI exists, `environment.mode: survey` runs profile-grounded questionnaires with conditional `ask_if` logic and descriptive segment statistics. Once you have early PRDs, PDF/DOCX specs, static screenshots, or authorized Figma nodes (`FIGMA_ACCESS_TOKEN` with `permissions.fetch_figma: true`), `environment.mode: auto` compiles them into Context, UI Cards, or a source-cited state graph for Persona review and interviews.

**How does Genesia reduce hallucinated UX feedback?**
Code enforces an experience-before-question gate so Personas cannot read interview or survey questions while exploring the product. Static and recorded state transitions require verbatim source quotations or increasing recording timestamps, `basis=automation` separates harness friction from product feedback, profile-only surveys mark unobserved UI claims as `not_observed`, and `genesia verify` checks SHA-256 hashes linking findings to participant answers and episode artifacts.

**Does Genesia send data to Microsoft or store API keys in task files?**
No. Genesia runs locally with no Microsoft usage-telemetry client, and `task.yaml` stores only the environment variable name (such as `OPENAI_API_KEY`). Newly created tasks keep `send_persona`, `send_materials`, `send_screenshots`, and `fetch_figma` disabled until you review and enable them.

**Can I re-analyze saved answers with a new focus without rerunning browser sessions?**
Yes. Run `genesia analyze RUN_DIR --focus "Your question" --language en` (or `zh-CN`) to verify existing evidence hashes and generate a new derived synthesis run from saved participant answers without opening new browser sessions or re-running Personas.

**How does Genesia fit alongside TinyTroupe, EDSL, UXAgent, Browser Use, or SaaS platforms like Maze and Synthetic Users?**
Multi-agent libraries like TinyTroupe simulate group dialogue, EDSL focuses on parameterized LLM surveys, UXAgent runs single-URL Playwright usability simulations, and Browser Use or Playwright MCP automate functional browser tasks. Commercial platforms such as Synthetic Users, Maze, UserTesting, Outset, Qualtrics, and Dovetail provide cloud-hosted synthetic panels, recruited human usability studies, AI-moderated interviews, or call repositories. Genesia serves teams needing an MIT-licensed, self-hosted Python toolkit where reusable Persona Agents independently experience PRDs, Figma/wireframe mockups, MP4 walkthroughs, or staged A/B `localhost` prototypes before answering interviews and surveys with SHA-256 verifiable evidence.

## Limits and Data Safety

- **Alpha software, not a hosted service.** Interfaces and artifact formats may change.
- **Synthetic, not representative.** Use results to form and inspect hypotheses, not to claim human validation or causal A/B effects.
- **Research support, not market proof.** Synthetic feedback does not establish actual demand, willingness to pay, adoption or retention.
- **Explicit data sending.** Your configured services may receive authorized profiles, materials and screenshots. Saved runs also contain research data.
- **Isolated prototypes only.** Browser actions can mutate server state; Genesia is not a security sandbox for production accounts.
- **Execution limits are not billing guarantees.** Model fees and provider behavior remain outside Genesia's control.

See [Security and data handling](SECURITY.md) and the [Persona data notice](data/README.md).
Genesia has no Microsoft usage-telemetry client; configured model and Figma requests are separate, explicit integrations.

## Development and Architecture

For offline coding, install `.[dev]` and run `python -m pytest -q`; no model key or browser is required for the default SDK suite.
See [Contributing](CONTRIBUTING.md) for optional integration tests, publication checks and release validation.
See the [SDK and CLI guide](docs/sdk-and-cli.md) for direct API use, model configuration and saved artifacts.

Use your own OpenAI-compatible model endpoint and execution budgets. The package runs locally;
model requests go to your configured provider, and saved research outputs stay in your chosen directory.
Genesia does not ship a hosted Persona Hub or multi-tenant service.
Read the [architecture guide](docs/architecture.md) for implementation details and extension boundaries.

## License and Notices

Genesia uses the [MIT License](LICENSE.txt). Third-party dependencies retain their own licenses; see [dependency declarations](pyproject.toml).
For help, use the [support guide](SUPPORT.md).

This project may contain trademarks or logos for projects, products, or services. Authorized use of Microsoft trademarks or logos is subject to
[Microsoft's Trademark & Brand Guidelines](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Use of Microsoft trademarks or logos in modified versions must not cause confusion or imply Microsoft sponsorship.
Third-party trademarks and logos remain subject to their owners' policies.
