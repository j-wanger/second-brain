---
name: A tool-using agent erased most of the gap between log cuts
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
  - {to: dont-prescribe-the-investigation, as: evidence+}
---
With a five-turn diagnosing agent holding grep, read and tail tools, quality spread across log reducers fell from 0.42 to 0.059; weak cuts cost more tool calls instead (raw 1.68 vs hybrid 0.97 per case).

## Sources
- notes/items/arxiv-org-abs-2605-28876.md: LogDx-CI section 4.4; 35 cases, one agent setup
- sources/repos/eyuansu62__LogDx.md: repo technical report; the weakest cut needed 2.60 tool calls per case against 0.97 for the top hybrid; one agent model, 18 of 350 rows over the 180k soft cap

## History
- 2026-11-17 b84: created from LogDx-CI
- 2026-11-17 b124: Sources line from the LogDx repo study
