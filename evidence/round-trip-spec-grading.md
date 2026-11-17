---
name: Grade a spec by whether a blind generator rebuilds passing code from it
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Grade a written spec by round trip: a frozen generator that never sees the source rebuilds the code from the spec alone, and the spec counts as good only if that code passes execution tests.

## Sources
- notes/items/arxiv-org-abs-2610-15708.md: SpecForge's objective; the refiner itself reads the reference code

## History
- 2026-11-16 b56: created from SpecForge
