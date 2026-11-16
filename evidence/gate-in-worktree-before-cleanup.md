---
name: Run the gate in the child's worktree before it is deleted
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Run the gate command, such as the tests, inside a child agent's worktree just before cleanup, return its result to the orchestrator, and count a timeout as a failure.

## Sources
- notes/items/gh-tintinweb-pi-subagents.md: pi-subagents workflow gate with a 10-minute timeout; read, not run; tri-state-gate-result labels a timeout inconclusive instead

## History
- 2026-11-16 b15: created from tintinweb/pi-subagents
