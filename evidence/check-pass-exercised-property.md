---
name: Ask whether a passing test exercised its property
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
  - {to: checker-kind-follows-the-spec-form, as: technique}
---
For each passing property test, check whether the property was really exercised, or only trivial inputs or a wrapper.

## Sources
- notes/items/red-anthropic-com-2026-property-based-testing.md: pass check inside the hypo command; unmeasured

## History
- 2026-11-16 b58: created from the Anthropic red team property-based testing post
- 2026-11-19 b168: attached to checker-kind-follows-the-spec-form as technique (promotion pass): a property check counts only if it exercised the property
