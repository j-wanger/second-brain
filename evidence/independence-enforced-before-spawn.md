---
name: Enforce reviewer independence and read-only access before launch
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Check the reviewer's independence and access before it starts: refuse a reviewer from the same provider resource pool before spawn, and reject write-enabled launch arguments before launch.

## Sources
- notes/items/arxiv-org-abs-2610-10961.md: Table 1 conditions 1 and 3 of a complete review
- sources/repos/dagoSte__squadra.md: registry.py refuses, at task creation and close, a reader from the author's own client unless a reason of up to 2000 bytes is recorded; a same-client read only adds to the counted one

## History
- 2026-11-16 b34: created from the cross-provider review fault-injection study
- 2026-11-17 b121: Sources line from the Squadra repo study
