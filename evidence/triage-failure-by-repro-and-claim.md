---
merged_into: triage-each-failing-property
name: Triage a failing property test by repro, realism and claim
kind: technique
attached_to:
  - {to: revise-self-tests-or-code, as: technique}
---
For each failing property test, ask: does it reproduce in a standalone script, is the input realistic, do callers already prevent it, and is the property actually claimed?

## Sources
- notes/items/red-anthropic-com-2026-property-based-testing.md: triage rubric inside the hypo command; unmeasured on its own

## History
- 2026-11-16 b58: created from the Anthropic red team property-based testing post
- 2026-11-16 m-b55: merged into triage-each-failing-property (b58, the same hypo.md triage rubric, from the Anthropic red team post)
