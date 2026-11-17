---
status: dropped
dropped_why: "verifier b75 (log 11571): per-PR test add, modify and delete odds do not test code eroding across iterations, and no idea states a test-suite maintenance claim"
name: Agent PRs added tests more and deleted them less, least in cleanup
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Within repositories, agent PRs added tests more often (OR 1.50 to 1.58), modified (0.70 to 0.76) and deleted (0.51 to 0.77) them less; the deletion gap was largest for test-only cleanup, smallest for linked tests.

## Sources
- notes/items/arxiv-org-abs-2610-35297.md: Table 5; measures whether a PR adds or deletes tests, not suite growth; coverage of production changes showed no difference

## History
- 2026-11-17 b75: created from the agent-versus-human testing PR study
- 2026-11-17 f-b75: dropped (verifier b75, log 11571): evidence+ on passing-code-still-erodes removed, since the study measures per-PR test edits, not suite growth or tangling; no idea covers test-suite maintenance (store_gap)
