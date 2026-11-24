---
name: On AppWorld and WebArena, twelve agents handled goal changes inserted mid-task worse than the same task given up front; on AppWorld, added goals fared far worse than swaps and drops
kind: finding
attached_to:
  - {to: busy-agent-input-steered-or-queued, as: evidence-}
---
Across twelve LLM agents on 2,250 intervention instances, every mid-task intervention type degraded performance against the revised task given up front; on AppWorld, adding a goal reached 20.4%, against 80.1% for swaps and 78.0% for non-cancel drops.

## Sources
- sources/web/aclanthology-org-2026-findings-emnlp-698-pdf.md: InterventionBench, Findings of EMNLP 2026; AppWorld and WebArena only; the intervention is the next user message at the halfway point of the reference trajectory; agents obeyed the intervention but failed to carry goals forward; doubling the WebArena action budget did not raise the add rate; no comparison with queueing the change as a turn after completion

## History
- 2026-11-24 b183: created; evidence- on busy-agent-input-steered-or-queued: input steered into a running task arrived and was obeyed, yet task success fell, most for added goals
- 2026-11-24 f-b183: verifier b183: name now limits the added-goal comparison to AppWorld and to swaps and non-cancel drops, the only comparison the source gives
