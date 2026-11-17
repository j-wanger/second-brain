---
name: Online step memory trailed no memory for the first 200 tasks
kind: finding
attached_to:
  - {to: memory-can-raise-task-outcomes, as: evidence-}
  - {to: retrieve-by-current-step, as: evidence-}
---
Memory that starts empty and grows as tasks stream in trailed no memory over the first 200 instances (-1), then gained about +9 to +10 per 100 instances late; the gain concentrated on hard tasks (+8.7 pp).

## Sources
- notes/items/arxiv-org-abs-2602-21611.md: learning curve in the subtask-memory paper; small run volumes never reach the dense-memory regime

## History
- 2026-11-16 b58: created from the subtask-level memory paper (arXiv 2602.21611)
- 2026-11-16 f-b58: also attached as evidence- to retrieve-by-current-step (verifier b58, log 8912): the curve is for that same subtask-memory method
