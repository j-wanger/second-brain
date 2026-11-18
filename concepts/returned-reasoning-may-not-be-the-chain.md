---
name: Returned reasoning text may not be the reasoning
aliases: [thinking summary, empty thinking block]
kind: principle
parent: check-the-scoring-instrument
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: thinking-can-eat-the-reply-cap, type: overlaps, why: "shared: billed reasoning tokens and returned text can diverge; differs: that idea is about the reply losing its budget, this about analysing the returned reasoning"}
---
Applied to reasoning text a model provider returns: it may be a summary, a fragment or empty rather than the chain that was billed. Check its length against billed reasoning tokens before analysing it as the model's reasoning.

## Implementations
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: the taxonomy compares returned thought text with billed thinking tokens per call and leaves out cross-model comparison, since two providers return a summary and one an empty signed block

## History
- 2026-11-17 b131: created from the agent-waste repo study
