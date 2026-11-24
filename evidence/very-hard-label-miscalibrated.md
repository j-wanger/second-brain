---
name: In one cost benchmark, author labels tracked results except very_hard
kind: finding
attached_to:
  - {to: check-difficulty-labels-against-outcomes, as: evidence+}
---
In one coding-agent cost benchmark's baseline arm (models pooled, 2 reps), author labels tracked success for easy to hard (1.00, .955, .841), but very_hard scored .909; the authors attribute it to 2 of 4 tasks being read-only chains.

## Sources
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: deliverables/TASK_DIFFICULTY_ANALYSIS.md; very_hard has only 4 tasks, and the cause is the authors' reading, not tested

## History
- 2026-11-24 b182: created from the PointFive cost benchmark, item 9
