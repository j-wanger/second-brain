---
name: "On-request skills lose at fetching, not at following"
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence-}
  - {to: separate-retrieval-from-use, as: evidence+}
---
Preloading a skill's full text raised how often agents triggered it, mostly for weak triggerers, but left skill use after triggering almost unchanged; going from 1 to 10 available skills lowered scores mostly through no skill call at all.

## Sources
- notes/items/arxiv-org-abs-2608-04828.md: Skill-Use Sec. 4.4 and 4.5; wrong picks stayed under a few percent and clustered on broad descriptions
- notes/items/arxiv-org-abs-2608-04828.md: 1 to 10 skills, Sec. 4.5
- sources/repos/JinyiHan99__Skill-Use-Bench.md: README: two open models triggered the skill at 0.324 and 0.337 under one harness and 0.650 and 0.706 under another, while their scores on triggered traces stayed near the leaders

## History
- 2026-11-16 b33: created from Skill-Use
- 2026-11-16 b33: the skill-count ablation logged as a second item
- 2026-11-17 b96: Sources line from the Skill-Use-Bench repo
