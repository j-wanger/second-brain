---
name: Cross-run memory as files the harness syncs
kind: technique
attached_to:
  - {to: durable-writes-run-by-the-harness, as: technique}
---
Expose cross-run memory as markdown files the agent edits with normal tools; the harness writes them before the run and syncs them after, capped at 16 KiB per file and 48 KiB total, so no memory call is forgotten.

## Sources
- sources/repos/github__gh-aw.md: ADR 27479 and comment_memory_helpers.cjs; the ADR's XML markers became code fences in the code

## History
- 2026-11-17 b128: created from the gh-aw repo study
