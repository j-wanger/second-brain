---
name: Concatenating both parents' prompts bloated them and caused a large drop
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A merge that concatenated both parents' prompt texts caused prompt bloat and one of three drops of 20 pp or more, on one benchmark; multi-seed reruns did not reproduce the large drops.

## Sources
- notes/items/arxiv-org-abs-2610-34027.md: combine_all on IFBench, section 4

## History
- 2026-11-16 b63: created from the GEPA merge diagnostic
