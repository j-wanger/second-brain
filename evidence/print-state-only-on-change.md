---
name: A waiting tool prints a state line only when it changes
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
A tool that waits on behalf of an agent prints a state line only when the state changes, so a long wait costs the agent a few lines of context.

## Sources
- notes/items/gh-prime-radiant-inc-shepherd-pr.md: pr-settle.py; unmeasured

## History
- 2026-11-16 b38: created from shepherd-pr
