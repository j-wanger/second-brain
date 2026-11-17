---
name: "Model-written wrong solutions were harder to kill than seeded bugs"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Natural mutants (plausible wrong solutions a model wrote that fail some test) were always harder for generated postconditions to kill than bugs the model was asked to insert.

## Sources
- notes/items/arxiv-org-abs-2310-01831.md: Tables 1-2; paired t-tests, weak design

## History
- 2026-11-16 b55: created, from the nl2postcond paper note
