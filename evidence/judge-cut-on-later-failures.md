---
name: Judge a test cut on later real failures
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
After a test-suite cut, check every later red run and review finding against the deleted tests, so the cut is judged on real failures after it, not only on the version where it was made.

## Sources
- notes/items/doi-org-10-1145-2635868-2635921.md: the note's application of the paper's later-version metric and its ISSTA 2018 follow-up (unmeasured)

## History
- 2026-11-16 b35: created from the test-suite reduction trade-offs paper
