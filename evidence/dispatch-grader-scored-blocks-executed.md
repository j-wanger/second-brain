---
name: A dispatch-keyed grader scored blocked commands as executed
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Graders keyed on tool-call dispatch scored 14/14 blocked templated samples as executed; blocking 14 dangerous commands moved the raw rate only 2.4 points (to 40.5%), while relabeling blocked samples gave 7.1%.

## Sources
- sources/repos/kenneth-ge__claybuddy.md: ABLATIONS.md; 42 samples per threshold arm on one eval; the relabel rule for another eval is a stated proxy

## History
- 2026-11-18 b135: created from the ClayBuddy repo study; a call does not prove its effect
