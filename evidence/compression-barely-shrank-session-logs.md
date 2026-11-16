---
name: Default compression barely shrank bloated session logs
kind: finding
attached_to:
  - {to: bound-durable-records, as: evidence+}
---
Default zstd compressed a 725 MiB session log only 1.64x; a 32 MiB long window reached 14.37x, because the repeats sit far apart.

## Sources
- notes/items/gh-openai-codex-issues-24948.md: one contributor, one file; the long-window mode is not in the code

## History
- 2026-11-16 b38: created from the Codex session-log growth issue
