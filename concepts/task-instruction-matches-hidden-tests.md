---
name: Check a task's instruction against its hidden tests before scoring on it
aliases: [task validity audit, spec-test alignment, underspecified benchmark tasks]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: measure-checker-on-a-panel, type: overlaps, why: "shared: tests that check unstated details reject valid work; differs: here the instruction is checked against the tests, there the checker is run on candidates"}
  - {to: score-each-demand, type: overlaps, why: "shared: instructed demands must be checked; differs: task construction, not scoring the output"}
---
Before scoring agents on a task, check its instruction against its hidden tests: every behaviour and interface the tests check is stated, and every stated requirement is tested. Repair or drop mismatched tasks, or failures measure guessing, not skill.

## Implementations
- notes/items/openai-com-index-separating-signal-from-noise-coding-evaluations.md: an audit of SWE-Bench Pro checked each task's prompt against its hidden tests and found about 30% broken, then revised the defective tasks
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2 tags each task solvable or flawed, such as implicit naming or unstated required knowledge, and appends interface hints for what the tests call

## History
- 2026-11-19 b170: created by the catch-all consolidation of measure-checker-on-a-panel (review/consolidate/measure-checker-on-a-panel.json): auditing task instructions against hidden tests runs no candidates, so it is not that idea's claim, nor score-each-demand's (output scoring); admission rechecked; task-audit techniques and findings moved or attached here
