---
name: A worst-case cost reservation stopped tasks far below real spend
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
A per-task cost rail reserving a worst-case bound before each call tripped a $6.00 limit at $0.45 of actual spend on screenshot-heavy tasks, stopping them at 13 and 22 rounds; such truncated tasks are not capability failures.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/osworld/METHODOLOGY.md; a smoke run, two tasks

## History
- 2026-11-18 b151: created from the Ouroboros repo study
