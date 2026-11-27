---
name: Check whether a fact the recording relied on has changed
kind: technique
attached_to:
  - {to: replay-diff-regression-noise-or-drift, as: technique}
---
Before calling a replay difference a regression, check whether facts the recorded run relied on have changed. Drift can explain a difference without erasing a real product failure; no fixed fact count or threshold applies.

## Sources
- sources/repos/lloydjf__ratchet.md: ratchet/judge/drift.py, domain- and date-filtered search (unmeasured here; see warm-cache-overstated-judge-reliability)

## History
- 2026-11-18 b138: created from the Ratchet repo study
- 2026-11-23 b177: drift-check-off-raised-recall-and-false-blocks (finding) attached to this technique
- 2026-11-27 evaluation closeout: statement revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
