---
name: A hook installer never replaces a hook it did not write
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
A hook installer never replaces an existing foreign hook. On any conflict it writes nothing and prints the exact line the user should add.

## Sources
- notes/items/gh-kenn-io-agentsview.md: agentsview's commit-trailer hook installer (read in code; unmeasured)

## History
- 2026-11-16 b46: created from agentsview
