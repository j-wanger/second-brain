---
name: Refuse learned context that reads as completion advice
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
  - {to: learned-context-states-facts-not-advice, as: technique}
---
Lint each learned fact before injecting it and refuse any that reads as completion or verification advice, so learned context describes the environment and never tells the agent it is done.

## Sources
- notes/items/arxiv-org-abs-2610-22732.md: envfacts.py lint_ok; the block is capped
- notes/items/gh-microsoft-tokeneconomizer.md: a regex refuses facts reading as skip, done, verify or don't

## History
- 2026-11-16 b30: created from TokenEconomizer
- 2026-11-16 b53: Sources line from the TokenEconomizer repo
- 2026-11-17 b96: also attached to learned-context-states-facts-not-advice, the admission rule this lint enforces
