---
name: Record an incident's origin, control gap and fix layer as separate fields
kind: technique
attached_to:
  - {to: attribute-by-run-boundary, as: technique}
---
Record incidents with separate fields: failing artefact, defect origin, environment evidence, control gap and fix layer. A missing gate is a control gap, never the origin; fix location is never evidence of origin; a rerun without change only contains.

## Sources
- notes/items/arxiv-org-abs-2611-06946.md: codebook_v1_1.md; a baseline failing the same way shows only non-regression

## History
- 2026-11-16 b34: created from the software-factory boundary study
