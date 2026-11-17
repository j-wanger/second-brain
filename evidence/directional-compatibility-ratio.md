---
name: Score an artifact's portability as a directional ratio per metric
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Score how well agent j uses agent i's spec as C(i to j) = Q(agent j, spec from i) / (Q(agent j, own spec) + epsilon), per metric, reporting each direction separately.

## Sources
- notes/items/arxiv-org-abs-2608-21208.md: Sec. IV compatibility ratio

## History
- 2026-11-16 b59: created from the spec portability paper
