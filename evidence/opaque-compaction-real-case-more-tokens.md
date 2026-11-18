---
name: On one real conversation opaque compaction answered more but cost more recall tokens
kind: finding
attached_to:
  - {to: compaction-carries-the-next-action, as: evidence+}
---
On one real 33,815-token conversation, opaque server-side compaction fully answered 8 of 12 question bundles against 6 of 12 for plaintext compaction, but used more recall input tokens, 5,779 against 4,288.

## Sources
- sources/repos/narumiruna__pi-extensions.md: case study frontier-2026-10-18; one private case, no full-context control or repeated probe, non-blinded grading, unequal reasoning settings

## History
- 2026-11-18 b143: created from the pi-extensions repo study
