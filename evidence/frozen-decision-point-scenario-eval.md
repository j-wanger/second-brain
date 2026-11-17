---
name: Test an orchestrator one frozen decision at a time
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Build a git workspace frozen at one decision point, stub the workers as JSON lines, run one orchestrator turn, and score only the files that turn left.

## Sources
- notes/items/gh-mariomagdy-foreman.md: foreman's scenario evals script

## History
- 2026-11-16 b46: created from foreman
