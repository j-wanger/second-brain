---
name: Flag output far more similar to a hidden reference than references are to each other
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
Compare an agent's output with two hidden, independently written correct implementations. Their similarity to each other is the baseline for independent work; a candidate far above it is a flag, not proof.

## Sources
- notes/items/gh-dodona-edu-dolos.md: the note's proposal, inferred and untested; small modules may all look alike, so a secondary signal at most

## History
- 2026-11-17 b82: created from the Dolos repo study
