---
name: "Returned reasoning text may not be the reasoning"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
It may be a summary, a fragment or empty rather than the chain that was billed. Check its length against billed reasoning tokens before analysing it as the model's reasoning.

## Sources
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: the taxonomy compares returned thought text with billed thinking tokens per call and leaves out cross-model comparison, since two providers return a summary and one an empty signed block

## History
- 2026-11-18 c: demoted from idea returned-reasoning-may-not-be-the-chain: 'Applied to reasoning text a model provider returns... check its length against billed reasoning tokens' is one invariant check of the kind the parent prescribes ('check it with invariants before trusting scores'), driven by provider behaviour.
