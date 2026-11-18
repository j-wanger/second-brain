---
name: "Score per-task outcome consistency as (2p-1)^2"
kind: technique
attached_to:
  - {to: report-repeat-success, as: technique}
---
Over K repeated runs, score each task's outcome consistency as (2p-1)^2, where p is its success rate: 1 means always the same outcome, 0 a coin flip.

## Sources
- notes/items/gh-princeton-pli-hal-harness.md: reliability_eval/metrics/consistency.py; using it to pick cells to repeat or drop is the note's inference
- notes/items/hal-cs-princeton-edu.md: HAL's reliability metrics also score trajectory consistency among successful runs by Jensen-Shannon distance over action distributions; K repeats multiply spend by K
- sources/repos/princeton-pli__hal-harness.md: reliability_eval/metrics/consistency.py derives (2p-1)^2 from the biased sample variance normalized by the Bernoulli maximum 0.25

## History
- 2026-11-16 b69: created from the HAL harness repo
- 2026-11-17 b69: attached the HAL site note
- 2026-11-18 b149: Sources line from the HAL harness repo study
