---
name: Enforce reviewer independence and read-only access before launch
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Check the reviewer's independence and access before it starts: refuse a reviewer from the same provider resource pool before spawn, and reject write-enabled launch arguments before launch.

## Sources
- notes/items/arxiv-org-abs-2610-10961.md: Table 1 conditions 1 and 3 of a complete review

## History
- 2026-11-16 b34: created from the cross-provider review fault-injection study
