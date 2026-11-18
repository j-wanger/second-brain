---
name: Compare compaction methods by capacity, with a full-context control
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
When comparing compaction methods, do not read equal nominal retention settings as equal information capacity, require an uncompressed full-context control to score at least 98% per fixture, and never configure one arm from its paired treatment's observed output.

## Sources
- sources/repos/narumiruna__pi-extensions.md: pi-codex-compact benchmark README

## History
- 2026-11-18 b143: created from the pi-extensions repo study
