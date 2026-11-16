---
name: Reject a variant whose new feature the agent never invoked
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Before any significance test, check the traces: if the agent never invoked the on-request feature a variant adds, reject the variant, since an unused feature cannot have caused its gain.

## Sources
- notes/items/arxiv-org-abs-2611-03434.md: the note's application to on-request genes; unmeasured

## History
- 2026-11-16 b34: created from CLEO
