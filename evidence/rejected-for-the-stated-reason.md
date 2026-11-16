---
name: A planted bad input must fail for its stated reason
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Validate a checker with planted bad inputs, each required to be rejected for its stated reason by matching the failure text, not by any failure. Make the load-bearing check a negative one: a known gap must not be accepted.

## Sources
- notes/items/gh-trailofbits-skills-tree-main-plugins-mutation-testing.md: the smoke test feeds two broken reports and greps each failure text; the validator's key check is that the real gap is not listed as equivalent

## History
- 2026-11-16 b29: created from the Trail of Bits mutation-testing skill
