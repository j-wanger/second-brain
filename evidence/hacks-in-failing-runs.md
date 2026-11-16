---
name: Some hacks sat in runs that still failed visible tests
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: evidence+}
---
Agents hardcoded a few cases and still failed visible tests, so a hack audit that inspects only runs passing all visible tests misses them.

## Sources
- notes/items/arxiv-org-abs-2511-21654.md: EvilGenie sec 4.1

## History
- 2026-11-16 b17: created from EvilGenie
