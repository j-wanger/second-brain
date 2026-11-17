---
name: Budget tests cap the size of always-read files, ceilings only falling
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Tests cap the size of every file the agent always reads (a 6 KB skill file, 2 KB stage pages, 64 KB references) and per-module lines; a ceiling may only move down.

## Sources
- notes/items/gh-mictx-spec-harness.md: tests/test_budget.py; references shrank from 228 KB to about 62 KB with the tests holding it; no measure of the effect on agent behaviour
- sources/repos/MicTx__spec-harness.md: repo study of test_budget.py; raising a ceiling needs a PR naming the incident it serves

## History
- 2026-11-16 b37: created from spec-harness
- 2026-11-17 b99: Sources line from the spec-harness repo study
