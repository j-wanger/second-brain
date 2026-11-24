---
name: On Python repair tasks, reference-patch size and structure was the strongest predictor of agent failure rate in one difficulty model
kind: finding
attached_to:
  - {to: understanding-not-editing-limits-agents, as: evidence-}
---
With difficulty defined as failure rate across multiple coding agents on 2,594 tasks, the Transformation group (size and structural complexity of the needed change) had the highest importance (26.9%) and strongest correlation (ρ=.412); held-out ρ ranged .476 to .621.

## Sources
- sources/web/arxiv-2611-05797.md: DARE; all tasks are Python issues with reference patches and the authors say broader validation is needed; the 26.9% importance is from the authors' own predictor; the held-out ρ range is for the whole predictor, not the Transformation group alone

## History
- 2026-11-24 b184: created; evidence- on understanding-not-editing-limits-agents: change size and structure was the leading difficulty signal here; statement unchanged, since "can be a poor gauge" does not assert the disputed part as settled
