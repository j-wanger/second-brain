---
name: Judge loop progress from git first, the agent's report second
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Count a loop iteration as progress first from changed files in git, then from a completion signal or the agent's reported status; an iteration where the agent only asked questions counts as neither progress nor stagnation.

## Sources
- sources/repos/frankbria__ralph-claude-code.md: lib/circuit_breaker.sh; a questions-only loop does not advance the no-progress counter (unmeasured)

## History
- 2026-11-17 b125: created from the Ralph repo study
