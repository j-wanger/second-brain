---
name: Validate the guide's examples against the specs before tests run
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Keep guides and sensors in sync: an examples-validate step checks the request and response examples against the specs before the tests run.

## Sources
- notes/items/martinfowler-com-articles-are-harnesses-worth-the-cost-html.md: guide-sensor sync in the experiment's harness; unmeasured

## History
- 2026-11-16 b54: created from Are Harnesses Worth the Cost?
- 2026-11-16 m-b51: pair-guides-with-sensors attachment moved to derived-knowledge-checkable-against-origin (the idea was dropped in f-b48 as a rival of enforce-advice-at-action-points; the b54 lane attached it after the drop)
- 2026-11-16 f-m-b51: moved from derived-knowledge-checkable-against-origin to enforce-advice-at-action-points, the heir f-b48 named for pair-guides-with-sensors (verifier m-b51, logs 8338, 8342): the source never says the examples are derived from the specs
