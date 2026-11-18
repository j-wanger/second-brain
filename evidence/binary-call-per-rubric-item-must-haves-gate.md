---
name: "One binary judge call per rubric item; every must-have gates the pass"
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Grade a rubric with one model-judge call per item answering only YES or NO, flip negative items, and pass the task only if every scored must-have item passes; items the judge left unscored are excluded.

## Sources
- sources/repos/scaleapi__SWE-Atlas.md: SWE Atlas qa evaluate_answer.py and judge system prompt; unmeasured

## History
- 2026-11-18 b154: created from the SWE Atlas repo study
- 2026-11-18 f-b154: verifier b154 (log 20473): an AND over must-have items is still one combined pass per task, not a result reported per class, so it does not carry out no-weighted-composite-score; per-item binary judging of each stated demand is score-each-demand's mechanism; moved there; statement unchanged
