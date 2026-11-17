---
name: State check earns half, judge the rest, pass needs both
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Score a preference task as 0.5 from a programmatic state check plus 0.5 times a model judge's rubric score at temperature 0, and count success only above 0.99, so any judge doubt fails the task.

## Sources
- sources/repos/ZJU-REAL__KnowU-Bench.md: order_lunch_tradeoff.py, base_prefrence_task.py, calc_paper_metrics.py; average scores still give partial credit; unmeasured

## History
- 2026-11-17 b109: created from the KnowU-Bench repo study
