---
merged_into: sound-before-complete-generators
name: Prefer sound input generators to complete ones
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Tell a property-test writer to prefer input generators that produce only legal inputs, even if they miss some, over generators that reach everything but also produce illegal inputs that fail correct code.

## Sources
- notes/items/arxiv-org-abs-2610-34487.md: Agentic-PBT prompt hypo.md, part 3; not ablated

## History
- 2026-11-16 b56: created from the property-test writers study
- 2026-11-16 m-b55: merged into sound-before-complete-generators (b56, the same hypo.md rule to prefer sound input generators to complete ones)
