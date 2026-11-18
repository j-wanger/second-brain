---
name: Test end to end against a fake model server
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Run end-to-end tests with the real binaries against local fake model HTTP servers that script the model's replies, so the whole runner is tested with no model call.

## Sources
- notes/items/gh-omnara-ai-omnara.md: the servicee2e build tag
- sources/repos/vincentkoc__tokenjuice.md: scripts/claude-e2e.mjs runs the real agent CLI against a loopback fake endpoint, comparing tool results in the next model request with and without the hook; only this native kind counts as integration evidence, not install or hook-contract checks (unmeasured)

## History
- 2026-11-16 b37: created from Omnara
- 2026-11-18 b162: Sources line from the tokenjuice repo study; statement unchanged
