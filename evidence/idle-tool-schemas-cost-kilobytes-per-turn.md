---
name: Registered tool schemas cost 10-15 KB per turn with no call
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A tool server with about 40 tools added 10-15 KB of schema to every model request even when no call occurred; pruning unused tools cut context by 8-12 KB per call in smoke workflows.

## Sources
- sources/repos/githubnext__gh-cao.md: stated in the project's research synthesis; smoke workflows only, no run count or model

## History
- 2026-11-17 b128: created from the Central Agentic Ops repo study
