---
name: Registered tool schemas can cost 10-15 KB per turn with no call
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A tool server with about 40 tools can add 10-15 KB of schema per turn even when no call occurs (an estimate); measured pruning of unused tools cut context by 8-12 KB per call in smoke workflows.

## Sources
- sources/repos/githubnext__gh-cao.md: stated in the project's research synthesis; smoke workflows only, no run count or model

## History
- 2026-11-17 b128: created from the Central Agentic Ops repo study
- 2026-11-17 f-b128: statement keeps the source's hedge (verifier b128, log 17787): the 10-15 KB figure is a 'can add' estimate; only the pruning figure is called measured
