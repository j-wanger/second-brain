---
name: Replace a file read with a marker once it goes stale
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Replace a file read in context with a marker once that file is edited later (stale) or read again (superseded).

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: read_lifecycle.py; its gain is stale-reads-dominate-read-bytes

## History
- 2026-11-16 b60: created from the Headroom repo study
