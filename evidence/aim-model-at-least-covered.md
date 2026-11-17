---
name: Aim the stall-time model call at the least-covered code
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
When code calls a model to help a stalled search, pick its target by sampling functions with probability proportional to 1 - covered/total, falling back to random when all is covered.

## Sources
- notes/items/gh-microsoft-codamosa.md: seeding.py target_uncovered_functions

## History
- 2026-11-16 b57: created from CodaMosa
