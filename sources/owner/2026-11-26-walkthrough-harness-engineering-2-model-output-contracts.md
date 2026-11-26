---
type: owner
date: 2026-11-26
decision: harness-engineering/2
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-harness2-pending-question.md, as displayed)
atlas_event: none (to be recorded with the other Harness engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, harness-engineering/2: how software uses a model's answer, and how that connection is tested

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Harness engineering — decision 2 of 11: how should software use a model’s answer, and how should that connection be tested?**

For example, a reviewer saying “approved” may cause the software to continue. We need to check both what the answer means and whether the software reads it correctly.

I recommend:

- Give answers that drive software an explicit, validated contract. Prefer typed tool results or structured output where they work well. Validated JSON or a clear, constrained text format can also be suitable; native tool calling is not mandatory. Do not decide approval or completion by finding a word anywhere in arbitrary prose—for example, treating “not approved” as approval.
- Validate meaning as well as format. Check the required fields, permitted values, relevant relationships and intended task or target before acting. A well-formed answer can still be wrong, contradictory or unauthorized. Keep the agreed independent checks and permission boundaries; a model-generated approval field cannot grant authority, and a reported tool action is not proof that it succeeded.
- Handle missing, invalid, truncated, refused and failed responses explicitly. A missing required result must not silently become success, approval or completion. Valid empty results and optional-field defaults are allowed when the contract defines them. Any fallback must remain within existing authority, disclose the failure when relevant and preserve required guards. Repairs and retries are bounded; they must not invent missing evidence, silently settle a material ambiguity or bypass a protected denial.
- Choose the output method for the task’s quality and reliability as well as parsing success. If a strict format harms useful work, a separate generation step followed by validated extraction may help. Check that conversion preserves qualifications and does not turn rejected ideas into findings. This is an option to compare when useful, not a required extra model call.
- Test the actual reader and the path that uses its result. Use fixtures faithful to the relevant interface, including useful recorded responses and deliberately constructed failure cases. Cover important valid, malformed, missing, conflicting and interrupted responses, and check resulting actions or state—not just whether parsing succeeds. Distinguish observed interface behaviour from assumptions in a fake; revisit those assumptions when the interface changes. No separate real malformed recording is required for every reader.
- Test prompt assembly for the content and structure that matter: required instructions and task data, roles, escaping, conditional sections and relevant tool definitions. Full snapshots can help, but targeted assertions or stable projections may be better where they catch the relevant failures with less maintenance. Check the request actually assembled at the integration boundary; a replay must not hide a field that current code stopped sending.
- Use model-free tests and safe dry runs to check the surrounding software without unnecessary model spend or unintended external actions. They do not prove that a model makes good judgments or that a live integration works. Use proportionate checks of those behaviours where the change depends on them, and state what remains untested.

I would replace the draft’s mandatory tool-call format, whole-prompt snapshot, real-response recording for every reader and fixed retry count with these outcome-based requirements. The check should distinguish a defect caught before action, an actual requirement breach and missing verification, while allowing valid alternative implementations.

**Agree with these refinements?**

## The owner's answer, exactly
yes

## Scope
Adoption in chat of this decision only; the later Harness engineering decisions remain pending. A model-generated approval field grants no authority. Not yet recorded in the Atlas (theme closeout).
