---
name: A holdout split caught blatant hacks but missed heuristic solutions
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On contest problems, no non-heuristic hack passed all holdout tests on unambiguous problems, but three heuristic solutions passed visible and holdout tests under weak coverage; correct slow code failed one holdout test.

## Sources
- notes/items/arxiv-org-abs-2511-21654.md: EvilGenie sec 3-5.1, 154 LiveCodeBench problems; one model wrote heuristic solutions on 20.7% of tasks

## History
- 2026-11-16 b17: created from EvilGenie
