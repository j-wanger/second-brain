---
name: A quarter of deleted passing tests lost coverage
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
Of 947 deleted tests that still passed (37% of deletions), 75% left branch coverage unchanged and 25% lowered it, for reasons the authors could not explain; sampled unchanged ones looked like moves or renames.

## Sources
- notes/items/doi-org-10-1145-2393596-2393634.md: FSE 2012, Section 4.4; six Java libraries

## History
- 2026-11-16 b35: created from the test-suite evolution study
