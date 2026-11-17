---
name: Test that every tool description says when to use it
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
A unit test asserts every agent tool description contains a when-to-use word (use, call, before, after, prefer), and another that no description promises a removed feature, since agents read tool descriptions, not docs.

## Sources
- sources/repos/Ataraxy-Labs__weave.md: crates/weave-mcp/src/server.rs tests (unmeasured)

## History
- 2026-11-17 b88: created from the weave repo copy
