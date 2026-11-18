---
name: A much shorter skill file raised resolution on a small sample
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Cutting an agent skill file from 107 to 20 lines raised resolution from 12% to 50% on 10 instances.

## Sources
- notes/items/arxiv-org-abs-2603-17973.md: TDAD Table 7, auto-improvement loop; 10 instances only, a hint
- sources/repos/pepealonso95__TDAD.md: paper.tex: 107 lines of 9-phase TDD instructions cut to 20 lines (fix, grep, verify); 15 iterations, 4 changes accepted; overfitting to the fixed eval set not ruled out

## History
- 2026-11-16 b51: created from TDAD
- 2026-11-18 b148: Sources line from the TDAD repo study
