---
name: "Check that a task's hidden tests follow from what the agent can see"
aliases: [task validity audit, spec-test alignment, underspecified benchmark tasks]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: measure-checker-on-a-panel, type: overlaps, why: "shared: tests that check unstated details reject valid work; differs: here the instruction is checked against the tests, there the checker is run on candidates"}
  - {to: score-each-demand, type: overlaps, why: "shared: instructed demands must be checked; differs: task construction, not scoring the output"}
  - {to: behaviour-coverage-against-intent, type: overlaps, why: "shared: identify which stated behaviours are checked and which remain unverified; differs: here the instruction is also checked for behaviours the tests check but never state"}
---
Before scoring on a task, check that what its hidden tests expect follows from the accessible task, project contract and relevant conventions. Correct mistaken instructions, tests or references, and keep material gaps and dropped cases visible.

## Implementations
- notes/items/gh-scaleapi-swe-bench-pro-os.md: SWE-bench Pro has humans add a Requirements list and a New Interfaces list to each task's instruction so the task is solvable from what the agent is shown (unmeasured)

## History
- 2026-11-19 b170: created by the catch-all consolidation of measure-checker-on-a-panel (review/consolidate/measure-checker-on-a-panel.json): auditing task instructions against hidden tests runs no candidates, so it is not that idea's claim, nor score-each-demand's (output scoring); admission rechecked; task-audit techniques and findings moved or attached here
- 2026-11-19 f-b170: verifier b170 (log 22924): removed the OpenAI and SWE-rebench V2 Implementations lines, which restated techniques already attached from the same notes (the OpenAI line's 30% also counted every defect class); overlaps relation with behaviour-coverage-against-intent added; underspecified-tasks-score-lower (evidence+) and label-task-defect-class (technique) attached; statement unchanged
- 2026-11-19 f-b170: verifier b170 (log 22924): SWE-bench Pro Implementations line added so the idea keeps a source line (lint) after the duplicate lines were removed; statement unchanged
- 2026-11-26 verification closeout: metadata aligned with the approved verification/9 (review/verification-9-metadata-2026-11-26.json): relation why (to behaviour-coverage-against-intent)
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
