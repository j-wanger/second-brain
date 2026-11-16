---
name: A footprint metric scored a deleted required check as an improvement
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence-}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On about 22 crafted edits, formatting and comments scored 0, a guard clause +14 and delegating to a helper −10; deleting a required validation also scored −14, and a hardcoded test-input hack cost the same as a general fix.

## Sources
- notes/items/parsimony-lasu-dev.md: Parsimony's adversarial validation tests, listed by the author as metric limits

## History
- 2026-11-16 b15: created from Parsimony
