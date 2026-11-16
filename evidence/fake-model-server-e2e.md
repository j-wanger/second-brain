---
name: Test end to end against a fake model server
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Run end-to-end tests with the real binaries against local fake model HTTP servers that script the model's replies, so the whole runner is tested with no model call.

## Sources
- notes/items/gh-omnara-ai-omnara.md: the servicee2e build tag

## History
- 2026-11-16 b37: created from Omnara
