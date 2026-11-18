---
name: Opaque server compaction kept all synthetic answers where a plaintext summary kept half
kind: finding
attached_to:
  - {to: compaction-carries-the-next-action, as: evidence+}
---
On 50K-token synthetic histories at density 120, an opaque server-side compaction retained all answers while a plaintext-summary compaction retained about half; the full-context control scored 675 of 675.

## Sources
- sources/repos/narumiruna__pi-extensions.md: benchmark CALIBRATION-V3.md; seed 111 only, diagnostic; synthetic exact-state recall, not coding quality; manual compaction; nominal retention settings are not equal capacities

## History
- 2026-11-18 b143: created from the pi-extensions repo study
