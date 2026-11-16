---
name: Filtering fixes by independently written tests raised precision
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Keeping only agent fixes whose separately written tests went fail-to-pass raised fix precision from about 20% to 47.8%, at about 20% recall, so such a gate filters rather than decides alone.

## Sources
- notes/items/arxiv-org-abs-2406-12952.md: SWT-Bench section 5.3

## History
- 2026-11-16 b25: created from SWT-Bench
