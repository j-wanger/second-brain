---
name: Confirm the eval moves when one element is inverted
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before trusting a search over context elements, run the best variant with one element inverted or deleted. If the score does not move, the task set cannot see that element, so "no effect" means nothing.

## Sources
- notes/items/gh-jameskomo-config-drift-checker.md: the note's proposed control for a context-gene search; untested (inferred)

## History
- 2026-11-16 b37: created from config-drift-checker
