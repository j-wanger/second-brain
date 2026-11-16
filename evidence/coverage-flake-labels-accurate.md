---
name: Changed-code coverage labelled most confirmed flakes
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Labelling a failure flaky when its test ran no changed code caught 4,846 of 5,075 confirmed flakes (95.5%), with 80 unconfirmed labels (1.5%), at 4.6% average overhead.

## Sources
- notes/items/cs-cornell-edu-legunsen-pubs-belletal18deflaker-pdf.md: DeFlaker on historical Java commits selected for known flaky tests; live, it found 87 unknown flaky tests across 96 projects
- notes/items/doi-org-10-1145-3476105.md: a 2021 survey restating DeFlaker: 96% of rerun-confirmed flakes found

## History
- 2026-11-16 b12: created from DeFlaker
- 2026-11-16 b35: Sources line added from the flaky-test survey
