---
name: Hold the tool catalog's size to a byte budget in a test
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Pin a tool server's serialized catalog size in a test, with a budget about 10% over the measured size (86,462 bytes against 96_000), so any increase needs review; offer a focused profile exposing only the tools a client needs.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/mcp/server_test.go and docs/mcp.md; the memory profile measured 21,219 bytes (unmeasured effect)

## History
- 2026-11-17 b134: created from the agentsview repo study
