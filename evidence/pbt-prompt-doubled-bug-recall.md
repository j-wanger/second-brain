---
name: Prompting for property-based tests doubled planted-bug recall
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
  - {to: checker-kind-follows-the-spec-form, as: evidence+}
---
One model's bug recall rose from 39.3% with an open "write a failing test" prompt to 81.2% with a property-based-testing prompt. Under the open prompt it found some bug on 97% of problems but all bugs on 12%.

## Sources
- notes/items/arxiv-org-abs-2605-15229.md: PBT-Bench section 4, Opus 4.8 in OpenHands, 60 minutes per problem
- conflicts with: named-technique-copied-in-form

## History
- 2026-11-16 b26: created from PBT-Bench
- 2026-11-19 b168: attached to checker-kind-follows-the-spec-form as evidence+ (promotion pass): property-based testing raised bug recall over an open failing-test prompt
