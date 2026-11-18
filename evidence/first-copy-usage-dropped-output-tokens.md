---
name: Keeping the first copy of each request undercounted output tokens
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
On one 28 day transcript history, counting the first copy of each streamed request instead of each field's maximum would have dropped 4.4% of subagent output tokens.

## Sources
- sources/repos/mdalexandre__claude-code-lean-agents.md: docs/ari/README.md; one user's history

## History
- 2026-11-18 b139: created from the claude-code-lean-agents repo study
