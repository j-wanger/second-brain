---
name: Code-based flaky-test detectors fell to a constant baseline on held-out projects
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
  - {to: trivial-baseline-beside-skewed-scores, as: evidence+}
---
Fixing fold leakage and splitting by project dropped published flaky-test detectors' weighted F1 from 0.95 to 0.80, equal to an always-flaky constant. On 54,468 tests, project-disjoint flaky-class F1 was 0.035-0.070 against 0.054; random CV gave 0.746.

## Sources
- notes/items/arxiv-org-abs-2607-09345.md: three reproduced detectors (RQ1) and C-IDoFT, 57 projects (RQ2); on FlakeBench, whose causes are visible in code, the same models reached 0.98
- notes/items/arxiv-org-abs-2607-09345.md: RQ2 numbers on C-IDoFT

## History
- 2026-11-16 b33: created from How Far Are We from Detecting Flaky Tests?
- 2026-11-16 b33: RQ2 numbers logged as a second item
