---
name: A footprint metric scored a deleted required check as an improvement
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence-}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On about 22 crafted edits, formatting and comments scored 0, a guard clause +14 and delegating to a helper −10; deleting a required validation also scored −14, and a hardcoded test-input hack cost 12 units, a general fix 14.

## Sources
- notes/items/parsimony-lasu-dev.md: Parsimony's adversarial validation tests, listed by the author as metric limits
- sources/repos/La5u__Parsimony.md: docs/adversarial-validation.md, analyzer 0.5.1-beta; tokens tied the hack and the fix on churn, units make the hack cheaper; size cannot detect it without a separate check

## History
- 2026-11-16 b15: created from Parsimony
- 2026-11-17 b97: Sources line from the Parsimony repo study; statement reworded: the hack costs 12 units against 14 for the general fix, not the same
