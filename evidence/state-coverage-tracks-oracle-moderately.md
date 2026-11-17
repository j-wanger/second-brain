---
name: A static oracle-state metric tracked oracle strength only moderately
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
State field coverage correlated with property count at r = 0.54 on Korat invariants and with mutation score at r about 0.45 on Defects4J assertions; the per-project r > 0.96 is measured along one growing suite, likely inflated.

## Sources
- notes/items/arxiv-org-abs-2510-03071.md: section IV; the inflation of the per-project figure by a monotone growth curve is the note's inference

## History
- 2026-11-17 b79: created from the State Field Coverage paper
