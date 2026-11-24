---
name: "One criterion clause on look-alike entities removed a judge's wrong verdicts"
kind: finding
attached_to:
  - {to: judge-criteria-over-judge-model, as: evidence+}
---
On a dev split, adding one prompt paragraph saying evidence about a similarly named entity does not count took a judge from 4 wrong of 63 applied verdicts, all on distractor fixtures, to 0 wrong of 60.

## Sources
- sources/repos/garrytan__gbrain.md: evals/take-grading/PREREGISTRATION.md; tuning split, not counted; single run per round; the parser also changed between rounds

## History
- 2026-11-23 b177: created from gbrain note item 47 (measurement lens)
