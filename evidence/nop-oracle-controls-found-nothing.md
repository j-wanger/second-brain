---
name: Nop and oracle controls found nothing on a curated benchmark
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On 55 scored SWE-bench Verified tasks, controls that the empty answer fails and the reference passes found nothing; every real finding came from static lint (3 Terminal-Bench tasks ship answers in-image) and the partial control.

## Sources
- notes/items/gh-bugyal-skeptic.md: such controls catch wiring mistakes, not weak tests; clean controls are no proof of a good grader

## History
- 2026-11-16 b21: created from skeptic
