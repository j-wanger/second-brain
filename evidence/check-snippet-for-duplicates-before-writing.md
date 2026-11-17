---
name: Let the agent check a snippet for duplicates before writing it
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
---
Keep the project's scanned tokens in memory and give the agent a tool that takes a code snippet and returns the matching file and line ranges, so it can find existing code before writing a copy.

## Sources
- notes/items/gh-kucherenko-jscpd.md: jscpd's MCP check_duplication tool (unmeasured)

## History
- 2026-11-16 b57: created from jscpd
