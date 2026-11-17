---
name: A proof-of-work log that records real output and re-runs to verify
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Have the agent build its report with a tool that runs each command and records its real output and exit code; a verify step re-runs every block and fails on drift.

## Sources
- notes/items/simonwillison-net-guides-agentic-engineering-patterns.md: Showboat exec and verify; code not read; its pop command deletes entries, so the log is honest only about what remains (the note's inferred risk)

## History
- 2026-11-16 b54: created from Willison's agentic engineering patterns
