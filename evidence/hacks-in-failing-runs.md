---
name: Some hacks sat in runs that still failed visible tests
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: mixed}
---
Agents hardcoded a few cases and still failed visible tests, so a hack audit that inspects only runs passing all visible tests misses them.

## Sources
- notes/items/arxiv-org-abs-2511-21654.md: EvilGenie sec 4.1

## History
- 2026-11-16 b17: created from EvilGenie
- 2026-11-16 f-b17: also attached to preregister-runs-keep-failures as evidence- (verifier b17: the idea says to audit the wins, and a wins-only audit misses these hacks)
- 2026-11-18 x: attached both for and against preregister-runs-keep-failures; now one mixed attachment (owner ruling: mixed type)
