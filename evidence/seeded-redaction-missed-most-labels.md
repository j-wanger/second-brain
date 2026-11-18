---
name: Seeded redaction still leaked most labelled value types
kind: finding
attached_to:
  - {to: keep-private-values-out-of-context, as: evidence-}
---
The same seeded redactor leaked 71% of all labelled values, since passwords, URLs, dates and account numbers were not covered; seeding only helps for values present in the owner's own data.

## Sources
- sources/repos/lemonadesaltbagel__veil.md: docs/RESEARCH.md, the limit beside seeded-values-beat-patterns-and-ner

## History
- 2026-11-18 b138: created from the veil repo study, the stated limit of the seeding result
