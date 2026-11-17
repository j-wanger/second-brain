---
name: "One-aspect assertions were more often correct but much weaker"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
With GPT-4, a prompt asking for one short assert checking one aspect raised accept@1 from 0.63 to 0.77 but cut mean bug-completeness from 0.85 to 0.52: scoring correctness alone would favour the weaker specs.

## Sources
- notes/items/arxiv-org-abs-2310-01831.md: Tables 1-2; paired t-tests over 12 configuration pairs, a weak design

## History
- 2026-11-16 b55: created, from the nl2postcond paper note
