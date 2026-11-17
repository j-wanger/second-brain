---
name: A mean partial-credit score hid an exact-success drop
kind: finding
attached_to:
  - {to: report-repeat-success, as: evidence+}
---
On WebShop one memory averaged a partial-credit score of 15.4 against a 15.1 baseline, yet reached exact success in 4 tries on 2% of tasks against 16%; four samples roughly doubled pass rates without changing the ranking.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: webshop pass@4 analysis; gpt-5.4-mini, temperature 1.0, n=50; the file's separate expel conclusion was retracted

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
