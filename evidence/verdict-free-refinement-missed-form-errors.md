---
name: Trajectory-only refinement trailed another label-free method on one model, not the other
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Trajectory-only refinement scored 0.477 against 0.611 for Harness², also label-free (0.390 initial), on a model whose errors the authors call mostly answer form; on another model it scored 0.634 against 0.651 at about a quarter of the cost.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: docs/methods/continual_harness.md, OfficeQA 172 questions as one stream, one run per configuration; paired gaps −13.4 [−20.3, −6.4] and −1.7 [−7.6, +4.1]

## History
- 2026-11-17 b96: created from the Hermit repo's Continual Harness notes
- 2026-11-17 f-b96: verifier b96 (log 14055): 0.611 is Harness², which sees no verdicts either, so 'with verdicts' was wrong; restated as method against method with the form-error reading attributed to the authors; detached from self-correction-needs-external-signal (neither arm had an outside verdict) and attached to select-changes-with-the-deployed-agent (the gap between the two methods depended on the model)
- 2026-11-17 f-fix-b99: verifier fix-b99 (log 14760): the source's 'about a quarter of the cost' restored, cut by the f-b96 rewrite; phrasing trimmed elsewhere
