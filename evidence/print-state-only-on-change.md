---
name: A waiting tool prints a state line only when it changes
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
A tool that waits on behalf of an agent prints a state line only when the state changes, so a long wait costs the agent a few lines of context.

## Sources
- notes/items/gh-prime-radiant-inc-shepherd-pr.md: pr-settle.py; unmeasured
- sources/repos/prime-radiant-inc__shepherd-pr.md: pr-settle.py prints a line only when the rendered state class changes plus one final line, and exits 3 on a terminal outcome, which the agent treats as a signal to act

## History
- 2026-11-16 b38: created from shepherd-pr
- 2026-11-18 b149: Sources line from the shepherd-pr repo study
