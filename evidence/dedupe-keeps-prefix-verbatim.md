---
name: Deduplicate log lines without merging distinct errors
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When deduplicating log lines, keep the text before the first ':' or '=' verbatim and normalize digits, hex and paths only after it; a normalizer applied to the whole line merged distinct errors.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: normalize_for_dedupe; the earlier merging is recorded in a code comment

## History
- 2026-11-16 b60: created from the Headroom repo study
