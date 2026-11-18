---
name: Label sampled hits, and turn each false-positive class into a fix and a test
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
To develop a detector rule, pin the code cohort and scanner version first, keep raw output, label each sampled hit true or false positive, and turn each false-positive class into a detector fix plus a regression test.

## Sources
- notes/items/gh-scanaislop-aislop.md: docs/research-program.md
- sources/repos/scanaislop__aislop.md: repo study, research-program.md: cohort defined before scanning, manifest kept stable across fixes, sampled findings marked true positive, false positive, needs-context or setup failure

## History
- 2026-11-16 b38: created from aislop
- 2026-11-18 b154: Sources line from the aislop repo study; statement unchanged
