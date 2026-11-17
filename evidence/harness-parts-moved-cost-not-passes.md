---
name: Removing harness parts left passes unchanged; an old default changed cost
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Inside one harness on one strong model, bash-only, no-shell and a year-old release all passed within one task of controls; the old release cost 0.44x because thinking was off by default.

## Sources
- notes/items/arxiv-org-abs-2610-04433.md: App. I; one model
- sources/repos/YangzeLiu__what-does-a-harness-buy.md: the data repo's table: 34 to 37 of 45 across settings, one run per row; the year-old release cost 0.73 against 1.83 USD per trial, self-reported list price

## History
- 2026-11-16 b18: created from What Does a Harness Buy?
- 2026-11-17 b108: Sources line from the paper's data repo
