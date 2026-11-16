---
name: Refuse learned context that reads as completion advice
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Lint each learned fact before injecting it and refuse any that reads as completion or verification advice, so learned context describes the environment and never tells the agent it is done.

## Sources
- notes/items/arxiv-org-abs-2610-22732.md: envfacts.py lint_ok; the block is capped

## History
- 2026-11-16 b30: created from TokenEconomizer
