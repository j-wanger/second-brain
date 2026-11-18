---
name: A worst-case cost reservation stopped tasks far below real spend
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
  - {to: limits-outside-the-agent, as: evidence-}
---
A per-task cost rail reserving a worst-case bound before each call tripped a $6.00 limit at $0.45 of actual spend on screenshot-heavy tasks, stopping them at 13 and 22 rounds; such truncated tasks are not capability failures.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/osworld/METHODOLOGY.md; a smoke run, two tasks

## History
- 2026-11-18 b151: created from the Ouroboros repo study
- 2026-11-18 f-b151: verifier b151 (log 20233): a measured cost of reserving a worst-case bound, the technique reserve-worst-case-before-forwarding carries for limits-outside-the-agent, so also attached there as evidence-; it limits how such a rail is computed, not the idea's claim that the limit sits outside the agent, so no rewording proposed
