---
name: Test generators that filter on the code kept tests that lock bugs in
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
On 287 buggy programs, a generate-only tool found the bug in 194 and validated it in 12 (4.2%); a filtering tool rejected 470 bug-finding tests and its suites validated the bug in 171 (59.6%); a repairing tool rejected 400.

## Sources
- notes/items/arxiv-org-abs-2412-14137.md: Table I; GPT-4o, four intro-course Python questions, single preprint; the repairing tool validated 62 and produced no suite for 196 (68.3%); percentages use mixed bases

## History
- 2026-11-16 b10: created from the test-generator design-choices preprint
