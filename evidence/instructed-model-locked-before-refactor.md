---
name: An instructed model locked the protected path before refactoring
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
Told by its instruction file to lock paths the user says not to modify, claude-sonnet-4-6 called lock on the protected directory before refactoring in 100/100 trials (Wilson 96.3-100%).

## Sources
- sources/repos/kenneth-ge__opencode-context-engineering.md: one synthetic project; a mock daemon, so the filesystem lock itself is untested; pass is any lock call on the path

## History
- 2026-11-18 b135: created from the opencode-context-engineering repo study
