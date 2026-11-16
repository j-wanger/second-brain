---
name: Debloating tools either cut needed code or kept most bloat
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
Against hand-built ground truth on 11 C programs, test-driven debloaters removed on average 71% and 73% of lines that should stay (Cov 55%). Static IR tools removed 0-6% of needed functions but kept 66-85% of unneeded ones.

## Sources
- notes/items/arxiv-org-abs-2604-17717.md: eight tools scored by False Removal and False Retention; ground truth by the authors, no released artifact; single-line C deletion, not LLM feature cuts
- notes/items/arxiv-org-abs-2604-17717.md: CovA (static heuristics around coverage) removed 29% of needed lines but kept 57% of the bloat

## History
- 2026-11-16 b33: created from the code-debloating ground-truth study
- 2026-11-16 b33: CovA and static-IR retention numbers logged as a second item of the same table
