---
name: At worker exit, fail the attempt if its own process still runs
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
When a worker agent exits, check for a live process it started or a lock it holds; if one exists, fail the attempt and name it, rather than accept the exit and its final text as done.

## Sources
- notes/items/gh-anthropics-claude-code-issues-100595.md: the note's proposal (estimate, untested); a builder ending on 'suite running, will report' would otherwise pass

## History
- 2026-11-16 b65: created from the Claude Code subagent background-stall issue
