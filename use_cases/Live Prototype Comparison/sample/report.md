# Dayline A/B Comparison [SIMULATED]

[Study scope and provenance](README.md) | [研究范围与来源](README_CN.md)

Public research edition. Findings, recommendations, participant counts and research limitations are retained. Internal infrastructure, credentials and raw request logs are omitted. Full source records remain unchanged and private.

Public display aliases: Design A corresponds to route /?design=b&research=1; Design B corresponds to route /?design=d&research=1. The study, participant order, answers, decisions and counts are recorded directly from the completed run.

Complete end-to-end 20-Persona run (autonomous multi-turn experience, 400 interview answers, and staged insight synthesis) executed with zero failed actions and zero errors.



> Reviewed synthetic example. Full profiles, model requests, session identifiers and complete traces are intentionally excluded.

## Summary

Dayline supported understandable supervision decisions, but the layouts served different needs: Design A favored close reading, while Design B favored tracking multiple items. Prioritize more reading space without losing B’s overview, then make correction paths easier to find when withholding authorization.

- Twelve participants preferred A’s reading space; eight preferred B’s status overview despite space constraints.
- Clear authorization boundaries did not always make the route back to correction clear.
- Participants judged content against requirements rather than treating acceptance, revision status or receipts as proof of quality.
- Synthetic Persona feedback, not research with real participants or a population estimate.

### Decision Snapshot
- **X Preference:** Design A: 12 (60.0%) · Design B: 8 (40.0%)

## Next actions

Prioritized from the evidence; ranking is decision support, not measured impact.


### 1. Add an expandable reading mode to B’s task-detail panel, with an easy return to the status board.
- **Target:** Design B
- Address the widespread space constraint while preserving the overview valued by all eight B supporters. Do not treat A’s preference advantage as grounds to remove multi-item awareness.
Based on: [f1](#finding-f1), [f2](#finding-f2)

### 2. In authorization views, make the route to request corrections explicit and place an optional reason field beside Decline.
- **Target:** Cross-version
- Participants sometimes wanted incomplete content corrected, not merely blocked. Reduce navigation while preserving the clear distinction between withholding permission and requesting revision; revision itself should not be presented as a missing capability.
Based on: [f4](#finding-f4), [f8](#finding-f8)

### 3. Make A’s revision-feedback field expandable so detailed requests can be reread alongside the artifact.
- **Target:** Design A
- Support checking precise instructions without disrupting the otherwise straightforward revision interaction. The evidence supports a readability improvement, not a claim of submission failure.
Based on: [f5](#finding-f5)

### 4. Keep B’s Save note control visible beside the note editor, including during keyboard navigation.
- **Target:** Design B
- Remove a separate discovery step from brief annotation while retaining the existing saving capability.
Based on: [f6](#finding-f6)

### 5. Add plain-language explanations beside technical action, Agent and receipt labels, then test comprehension.
- **Target:** Cross-version
- Localized vocabulary barriers persisted despite clear orientation. Preserve precise permission boundaries while making labels understandable rather than simplifying away their meaning.
Based on: [f9](#finding-f9), [f8](#finding-f8)

### 6. Run a follow-up study with inspectable, work-relevant artifacts and supporting sources, asking participants to verify corrections before deciding.
- **Target:** Cross-version
- Establish whether the evidence available supports substantive judgment. Preserve requirement-based review and withholding; do not infer missing production capabilities from synthetic content.
Based on: [f7](#finding-f7)

## Findings



<a id="finding-f1"></a>

### Design B - Expand reading space without sacrificing the overview
Nineteen comparison answers described A’s roomier reading arrangement. All 20 B presentation answers reported cramped details, compressed cards, clipped text or reduced reading comfort with details open. This concerned inspecting wording and evidence, not simply avoiding careful review.

The preference groups change the design decision: all 12 Design A supporters prioritized reading space, while all eight Design B supporters valued status groups or transitions despite space compromises. Replacing the overview entirely would discard a meaningful minority priority.

Evidence contributors: 20 from cited supporting answers; 0 from cited counter answers. These sets may overlap and are not votes on every claim.

<details><summary>View evidence details</summary>

- Nineteen answers described A’s roomier reading or list-and-detail arrangement. Participants checking wording, corrections or linked feedback reported that B required more scrolling or cramped content and board titles. Several explicitly prioritized A’s reading space; one instead prioritized B’s overview for quick catch-ups despite acknowledging the crowding. (supporting answers: 19; counter answers: 0)
- All 12 Design A supporters prioritized its larger reading or task-detail area over keeping the full status board visible. Their intent was to inspect wording, messages, drafts or documentation carefully. (supporting answers: 12; counter answers: 8)
- All eight Design B supporters valued status groups or transitions for identifying what needed them and what had progressed. They retained that preference despite reported or anticipated reading-space and card-title constraints. (supporting answers: 8; counter answers: 12)
- All 20 answers reported cramped details, compressed cards, clipped text, or reduced reading comfort with details open. Keeping the board visible nevertheless preserved context for some participants, making this a context-versus-reading-space tradeoff rather than an unqualified rejection of the layout. (supporting answers: 20; counter answers: 0)
- To validate: The reports do not establish reading errors, better review accuracy or a causal layout advantage.

</details>

<a id="finding-f2"></a>

### Design B - Design B made attention states understandable
All 20 respondents described B as separating work needing their attention from ongoing or handled work. Status headings, cards and simulated movements helped participants follow scope, revision and decision states without reconstructing conversations. This supports the overview’s orientation value, but does not establish which competing items participants prioritized or ignored.

Evidence contributors: 20 from cited supporting answers; 0 from cited counter answers. These sets may overlap and are not votes on every claim.

<details><summary>View evidence details</summary>

- Participants seeking to catch up without reconstructing conversations reported that task states, status groups and scope records helped distinguish ongoing work from work needing input. (supporting answers: 6; counter answers: 0)
- All 20 respondents described Design B as separating work needing their attention from ongoing or handled work. Cards and detail prompts commonly clarified the next review, scope or authorization step. (supporting answers: 20; counter answers: 0)
- All 20 answers described status headings or card movements as helpful for identifying attention needs or following simulated progress. Reports included scope confirmation, revision cycles, acceptance, decline, and distinguishing authorization from receipt. (supporting answers: 20; counter answers: 0)
- To validate: Catch-up time and prioritization quality were not established.

</details>

<a id="finding-f3"></a>

### Design A - Design A preserved context but sometimes delayed message inspection
Keeping the task list, history and adjacent decision panel available helped participants stay oriented and resume review. Several nevertheless had to scroll past authorization details to reach the message they wanted to judge. Participants differed over whether permission boundaries or message content should come first.

Queue summaries also had a tradeoff: two participants found that summaries clarified next steps while reducing the number of visible tasks.

Evidence contributors: 18 from cited supporting answers; 1 from cited counter answers. These sets may overlap and are not votes on every claim.

<details><summary>View evidence details</summary>

- Participants sought to avoid reconstructing conversations. Keeping revisions, feedback, goals or history together was useful for understanding and resuming work. (supporting answers: 5; counter answers: 0)
- Participants reported that the visible task list and adjacent decision panel helped them stay oriented and inspect action boundaries. Several nevertheless had to scroll past authorization details to reach the message they wanted to judge. (supporting answers: 16; counter answers: 1)
- Two participants reported that enabling summaries made next steps clearer but reduced the number of visible tasks. Other accounts showed that full titles supported recognition and that the active filter affected which work appeared. (supporting answers: 4; counter answers: 0)
- To validate: These reports do not establish an optimal information order or queue density.

</details>

<a id="finding-f4"></a>

### Withholding a send did not always reveal how to correct it
In A, four participants understood the sending decision but were uncertain how to correct an already accepted update. Four A effort answers separately described navigating to Workstream to record a decline reason or missing-content request. These counts describe different reported issues and should not be added.

In B, one participant wanted a missing plan added, did not encounter a revision route in the authorization view, and declined sending before stopping. The intent was correction, not merely prevention of sending; a clear decline therefore did not necessarily complete the intended workflow.

Evidence contributors: 6 from cited supporting answers; 2 from cited counter answers. These sets may overlap and are not votes on every claim.

<details><summary>View evidence details</summary>

- Four participants understood the sending decision but reported uncertainty about getting an already accepted update corrected. Their intent was to obtain missing content or request revisions, rather than merely prevent sending. (supporting answers: 4; counter answers: 1)
- Four answers described an extra Workstream step to leave a reason or missing-content request and preferred an explanation option beside Decline. The decision interaction itself was described as straightforward in several accounts. (supporting answers: 4; counter answers: 0)
- A participant wanted a missing plan added to a message but did not encounter a revision route in the authorization view, so declined sending and stopped. (supporting answers: 1; counter answers: 1)
- To validate: These encounters establish discovery and navigation friction, not that revision or audit recording was unavailable.

</details>

<a id="finding-f5"></a>

### Design A - Design A’s revision box made feedback harder to check
Five answers described a narrow revision-feedback box that made detailed requests harder to reread, despite otherwise straightforward revision interactions. Participants wanted to verify their own wording and acceptance criteria while retaining the output’s context.

Evidence contributors: 5 from cited supporting answers; 0 from cited counter answers. These sets may overlap and are not votes on every claim.

<details><summary>View evidence details</summary>

- Five answers described a narrow revision-feedback box as making detailed requests harder to check, despite otherwise straightforward revision or task interactions. The friction concerned reviewing the participant's own wording, not a reported inability to submit changes. (supporting answers: 5; counter answers: 0)
- To validate: No submission errors or lost text were established.

</details>

<a id="finding-f6"></a>

### Design B - Design B separated note entry from discovering Save note
Three participants reported scrolling or pressing Tab before Save note became visible. They found the control, but locating it added effort to lightweight annotation, particularly when recording a brief explanation or working during a short break.

Evidence contributors: 3 from cited supporting answers; 0 from cited counter answers. These sets may overlap and are not votes on every claim.

<details><summary>View evidence details</summary>

- Three participants reported needing to scroll or press Tab before Save note became visible. They found the control but preferred more obvious access, particularly for brief explanations or short breaks. (supporting answers: 3; counter answers: 0)
- To validate: The reports do not establish failed saving or lost notes.

</details>

<a id="finding-f7"></a>

### Content evidence mattered more than workflow status
Across both designs, participants compared outputs with requirements and prior feedback. Some found corrections sufficient; others withheld acceptance while seeking practical steps, simpler explanations or confirmation that requested changes were addressed. Eight B participants stopped with requested changes, findings or returned versions still needing inspection.

Evidence needs depended on the decision. Scope descriptions could support choosing a research boundary without establishing trust in the resulting findings. Inspectable sources, supporting records and task-specific outputs remained important for substantive verification. One B participant seeking QA evidence encountered an acceptance summary rather than the checklist sought.

Evidence contributors: 20 from cited supporting answers; 2 from cited counter answers. These sets may overlap and are not votes on every claim.

<details><summary>View evidence details</summary>

- Participants compared visible content with task requirements, feedback and changes. Missing next-week plans prompted reported declines or withheld approval; missing setup instructions prompted revision requests. One participant instead accepted documentation because the corrections addressed the supplied feedback. (supporting answers: 12; counter answers: 1)
- Scope descriptions and time estimates supported keeping research focused on six individual tools. Trust in substantive findings or use in participants’ own work remained conditional on inspectable sources, supporting records or task-specific outputs. (supporting answers: 9; counter answers: 0)
- Participants qualified the usefulness they reached: sample workflow clarity did not establish suitability for their own tasks or confidence in substantive outputs. A specific minority concern was that a completed QA item exposed an acceptance summary rather than the checklist sought for inspection. (supporting answers: 20; counter answers: 0)
- Participants seeking factual verification or QA evidence distinguished an accepted artifact or receipt from evidence that the underlying work was reliable. (supporting answers: 4; counter answers: 0)
- Participants compared document wording and highlighted changes with previous feedback and task requirements. Some found the corrections sufficient; others still needed practical starting steps, simpler explanations, or verification that their feedback had actually been addressed. (supporting answers: 10; counter answers: 2)
- Participants understood revision requests as recording feedback while withholding acceptance. Several deliberately left documents unaccepted because a returned version, version number or history inspection did not establish that the result was ready. (supporting answers: 9; counter answers: 0)
- Eight participants stopped with requested changes, findings or returned versions still needing inspection. Confirming feedback or understanding the next review step was distinct from accepting the output. (supporting answers: 8; counter answers: 0)
- To validate: Synthetic content and untested evidence paths do not establish that production evidence capabilities are missing or that revisions failed.

</details>

<a id="finding-f8"></a>

### Bounded permission supported deliberate stopping and withholding
Participants distinguished acceptance from publication, authorization from delivery, and local notes from instructions sent to an Agent. Message previews, destinations and version-specific, one-time boundaries informed permission decisions without requiring authorization.

Some declined or withheld permission because content was incomplete; others left authorization untouched while exploring. Stopping with an unresolved revision or declined send was therefore a meaningful endpoint, not evidence that the participant approved the work or failed to understand the workflow.

Evidence contributors: 20 from cited supporting answers; 10 from cited counter answers. These sets may overlap and are not votes on every claim.

<details><summary>View evidence details</summary>

- Participants checked message content, destination, version and one-time permission boundaries. Some considered this sufficient for simulated authorization, while others deliberately left authorization untouched because they were exploring. Acceptance, authorization and confirmed outcome were treated as distinct. (supporting answers: 9; counter answers: 3)
- Participants described authorization as bounded permission rather than proof of delivery. Confirmations also reinforced that declining kept messages unsent, drafts did not start agents, and acceptance did not authorize publication. (supporting answers: 15; counter answers: 0)
- Several participants ended with an explicitly unaccepted draft, declined send or unresolved revision. Others reported accepting a sample revision or reaching a simulated receipt, showing different decision endpoints rather than a single completion path. (supporting answers: 8; counter answers: 5)
- Message previews, named destinations and version-specific, one-time permission boundaries informed authorization decisions. Those details were sufficient for some participants to try the simulation, but others withheld authorization or declined because the message lacked the requested next-week plan. (supporting answers: 3; counter answers: 2)
- Participants understood scope confirmation as task-specific, document acceptance as separate from publishing, and saved notes as local rather than instructions sent to an agent. (supporting answers: 11; counter answers: 0)
- Participants discussing external actions distinguished one-time, version-and-destination-specific authorization from delivery. Some read the message before acting; a minority declined or withheld permission and understood the message to remain private and unsent. (supporting answers: 5; counter answers: 0)
- To validate: These reported distinctions do not establish real-world delivery reliability or willingness to authorize real external actions.

</details>

<a id="finding-f9"></a>

### Clear orientation did not eliminate terminology barriers
Participants could understand the supervision model while struggling with supporting vocabulary. Nine B respondents reported difficulty interpreting document, action or Agent terminology. A also drew reports of technical action names, Agent names and receipt terminology requiring interpretation.

Minority stopping accounts in both designs indicated that technical-wording help would be needed before proceeding further. This qualifies workflow clarity: knowing where to act did not always mean understanding the represented work or consequences.

Evidence contributors: 12 from cited supporting answers; 3 from cited counter answers. These sets may overlap and are not votes on every claim.

<details><summary>View evidence details</summary>

- Participants understood Design A as a place to inspect delegated work and make decisions. Status labels, review panels and plain-language authorization guidance clarified next steps, while technical action names, agent names and receipt terminology sometimes required interpretation. (supporting answers: 9; counter answers: 0)
- One participant understood enough to stop the initial exploration but said help with technical terms would be necessary before going further. (supporting answers: 1; counter answers: 0)
- Nine respondents reported difficulty interpreting document, action or Agent terminology. Their intent was to understand outputs, action consequences or Agent suitability; requests for simpler wording were reported suggestions, not demonstrated improvements. (supporting answers: 9; counter answers: 3)
- A minority understood the decision record but still questioned practical fit: one found technical examples less straightforward than existing notes and messages, while another wanted technical-wording guidance before a real handoff. (supporting answers: 2; counter answers: 0)
- To validate: The reports do not establish that all terminology was unclear or that a particular wording remedy would work.

</details>

## Limitations

This was a synthetic, self-directed tryout with 20 personas, no real Agent execution or external actions, and local isolated storage. Fixed A-then-B order permits learning and carryover, so preferences are descriptive rather than causal comparisons. Unvisited paths are not failures; execution records verify control clicks and sequence, not substantive review, satisfaction or completion. No configured segments were supplied.


## Public sample

[20 complete journey GIFs](index.html) · [Source lineage and file hashes](manifest.json)

Private source appendices, profiles and raw execution records are not distributed.
