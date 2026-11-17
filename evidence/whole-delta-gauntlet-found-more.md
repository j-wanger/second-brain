---
name: A whole-change review found defects every slice review had passed
kind: finding
attached_to:
  - {to: review-whole-change-after-slices, as: evidence+}
---
After every slice passed its own reviews, a whole-change review by four mechanisms still found 2 P1 and 13 P2 confirmed defects; one 32-agent adversarial workflow alone gave 25 confirmed findings plus 7 completeness gaps.

## Sources
- sources/repos/Fission-AI__OpenSpec.md: one branch, one run; findings overlap and are not attributed per mechanism; no false-positive rate beyond all listed findings being confirmed

## History
- 2026-11-17 b93: created from the OpenSpec repo study
- 2026-11-17 f-b93: reattached from union-of-checkers-catches-more to the new review-whole-change-after-slices (verifier b93, log 13786): findings are not attributed per mechanism, so it cannot show the union beats the best single checker
