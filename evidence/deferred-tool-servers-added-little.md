---
name: With deferred tool definitions, tool servers added little to a subagent's start
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
When each tool server's full definitions load only on use, connecting the servers added about 15k tokens to a subagent's first request (121.5k against 106.2k without them); instruction files and the skills list made up most of the rest.

## Sources
- sources/repos/mdalexandre__claude-code-lean-agents.md: README; Claude Code 2.1.301, one heavy setup, a headless all-tools subagent; no trial count

## History
- 2026-11-18 b139: created from the claude-code-lean-agents repo study
