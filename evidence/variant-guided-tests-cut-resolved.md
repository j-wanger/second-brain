---
name: Tests aimed at surviving variants cut agents' resolved rates
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Tests generated against surviving variants cut top-10 agents' resolved rate by 4.2 to 9.0 points, about 2.75 times an earlier augmentation; tests from model-written survivors killed 20-31 patches per agent, from operator survivors 3-5.

## Sources
- notes/items/arxiv-org-abs-2604-01518.md: PROBE section 4, Table 7; one model family
- notes/items/arxiv-org-abs-2604-01518.md: a manual check of 66 patches the added tests rejected found all truly invalid, with one ambiguous case
- notes/items/arxiv-org-abs-2604-01518.md: the added tests raised patch-region line coverage 10.8 points and branch coverage 9.5 points

## History
- 2026-11-16 b26: created from PROBE
