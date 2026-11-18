---
name: "Classify each missed instruction by kind and by position"
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
For each missed instruction, a code check labels it a modification when an 80% prefix of the required word appears, otherwise an omission, and compares miss rates in the last third of the instruction list with the first third.

## Sources
- sources/repos/distylai__distylai.github.io.md: src/analysis.py in the IFScale benchmark: prefix-match error classes and an early-versus-late recency ratio

## History
- 2026-11-17 b122: created from the IFScale repo note
