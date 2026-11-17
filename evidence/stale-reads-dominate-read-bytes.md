---
name: Most file-read bytes in context were stale
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
In one compression tool's measured agent traffic, 67% of file-read bytes in context were stale (the file was edited later) and 12% superseded (the file was read again).

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: the vendor's own traffic; unverified for other harnesses

## History
- 2026-11-16 b60: created from the Headroom repo study
