---
name: Compress history past a token threshold, tool outputs separately
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Compress the history when it exceeds a token threshold, keeping the last turn verbatim, and compress long tool outputs with a separate compressor and threshold.

## Sources
- notes/items/arxiv-org-abs-2510-00615.md: ACON; history threshold 4096 chosen by ablation, keep last 1 turn; observation threshold 1024

## History
- 2026-11-16 b29: created from ACON
