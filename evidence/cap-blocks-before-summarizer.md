---
name: Cap each history block and the whole tail before summarizing
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before serializing a transcript for a summarizer, cap each block (4000 characters of text, 500 per tool use or result), then keep only the last 250_000 characters of the whole.

## Sources
- sources/repos/cai-jianfeng__compact-bench.md: harness/cb_common.py H_CAP and block caps; unmeasured

## History
- 2026-11-17 b117: created from the compact-bench repo
