---
merged_into: sound-before-complete-generators
name: Generate only inputs the code expects, before covering all of them
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Property-test input generators should be sound (only inputs the code expects) before complete; 90% coverage of the domain is good enough, and add no size caps the code does not need.

## Sources
- notes/items/red-anthropic-com-2026-property-based-testing.md: the hypo command strategy guidance; unmeasured

## History
- 2026-11-16 b58: created from the Anthropic red team property-based testing post
- 2026-11-16 m-b55: merged into sound-before-complete-generators (b58, the same hypo.md strategy guidance, from the Anthropic red team post)
