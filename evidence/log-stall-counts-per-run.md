---
name: Log deterministic stall counts per run before building a stop monitor
kind: technique
attached_to:
  - {to: early-stop-pays-above-break-even, as: technique}
---
Count cheap stall signals in every run, such as the same action repeated against unchanged feedback, a no-edit streak and an unchanged failure count, so the data later shows whether stalled runs are worth cutting.

## Sources
- notes/items/arxiv-org-abs-2609-02783.md: the note's plan, drawn from EarlyEval's behavioural features; deterministic, needs no model

## History
- 2026-11-17 b77: created from EarlyEval
