---
name: Too few or repeated rubric levels gave meaningless classifier scores
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
One classifier question on one session scored 0.00 with two rubric levels, 0.01 with three and 0.55 with ten; three identical levels turned an unmistakably angry session's 1.00 into 0.66, a well-formed meaningless number.

## Sources
- sources/repos/FailproofAI__failproofai.md: single question and session per comparison; a small hosted classifier, version and trials not stated; the docs advise three to five distinct levels

## History
- 2026-11-17 b93: created from the failproofai repo study
