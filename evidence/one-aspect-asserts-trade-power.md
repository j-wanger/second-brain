---
name: "One-aspect assertions were more often correct but much weaker"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
With GPT-4, a prompt asking for one short assert checking one aspect raised accept@1 from 0.63 to 0.77 but cut mean bug-completeness from 0.85 to 0.52: scoring correctness alone would favour the weaker specs.

## Sources
- notes/items/arxiv-org-abs-2310-01831.md: Tables 1-2; paired t-tests over 12 configuration pairs, a weak design; weaker alone, the union of one-aspect checks recovers some power (no figure given)

## History
- 2026-11-16 b55: created, from the nl2postcond paper note
- 2026-11-16 f-b55: Sources line notes that the union of one-aspect checks recovers some power (verifier b55, missed item at log 8350); statement unchanged
