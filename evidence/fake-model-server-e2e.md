---
name: Test end to end against a fake model server
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: dry-run-without-the-model, as: technique}
---
Run end-to-end tests with the real binaries against local fake model HTTP servers that script the model's replies, so the whole runner is tested with no model call.

## Sources
- notes/items/gh-omnara-ai-omnara.md: the servicee2e build tag
- sources/repos/vincentkoc__tokenjuice.md: scripts/claude-e2e.mjs runs the real agent CLI against a loopback fake endpoint, comparing tool results in the next model request with and without the hook (unmeasured)

## History
- 2026-11-16 b37: created from Omnara
- 2026-11-18 b162: Sources line from the tokenjuice repo study; statement unchanged
- 2026-11-18 f-fix-b163: tokenjuice Sources line cut back to the fake-endpoint technique (verifier fix-b163, log 21977): item 8's graded integration evidence is an instance of check-a-setting-by-its-effect, which is full, so it is held in the log with restore text for an owner ruling rather than stored on a technique for room
- 2026-11-22 b176: also attached to dry-run-without-the-model as technique (second-source pass: an independent second source for that idea; both verifiers accepted)
