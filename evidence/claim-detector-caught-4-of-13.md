---
name: A done-claim detector missed most ordinary done-claims until widened on a corpus
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A regex done-claim detector caught 4 of 13 ordinary done-claims; additive patterns raised it to 11 of 13 with 0 new false fires on the accumulated corpus. Result-claims such as "the tests pass" stay undetected by design.

## Sources
- sources/repos/PrimeFoldTools__Andon.md: DEFECT_LEDGER.md; a 13-example reported set plus the repo's checked-in corpus; inputs outside the corpus can still expose regressions

## History
- 2026-11-17 b102: created from the Andon repo study
