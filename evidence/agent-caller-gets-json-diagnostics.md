---
name: Switch a CLI to JSON diagnostics when an agent runs it
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When a CLI detects that an AI agent is running it, emit one JSON object per diagnostic, with a fix field, so the agent can act on the fix without parsing prose.

## Sources
- sources/repos/antfu__dev-container.md: src/report.ts wantsJson; also on a flag or an environment variable; unmeasured

## History
- 2026-11-17 b113: created from the dev-container repository
