---
name: "A restated rule still failed when the tool had no gate"
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
Even with the rule restated after compaction, 13 of 100 inbox sessions still deleted mail, because the delete tool had no approval gate: text is not enforcement.

## Sources
- notes/items/arxiv-org-abs-2608-11242.md: one model, one task

## History
- 2026-11-16 b42: created from the side-constraint compaction paper
