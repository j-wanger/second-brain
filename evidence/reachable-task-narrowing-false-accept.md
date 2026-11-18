---
name: Narrowing the test to reachable tasks rarely applied, and once false-accepted
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Restricting the paired test to tasks an edit's diff can reach applied to 2 of 7 real edits; an earlier, looser version narrowed one edit to 4 tasks at SE 0.0046 and accepted a docstring-only change on two flipped rollouts.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: core/cap_evolve/footprint.py; one run, 7 candidates, 30 validation tasks, measured on existing rollouts; the technique is zero-unreachable-task-deltas

## History
- 2026-11-18 b156: created from the cap-evolve repo study
