---
name: Pin the seed of random-input tests used for grading
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When generated-input tests grade work, pin the seed or count kills over fixed seeds; a default time-based seed can kill a mutant on one run and let it survive the next.

## Sources
- notes/items/gh-dubzzz-fast-check.md: fast-check's default seed is Date.now(); the note's advice for a grader (unmeasured)

## History
- 2026-11-16 b57: created from fast-check
