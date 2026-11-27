---
name: "Size a search budget by the exploration it buys, and record how much happened"
aliases: [max evals too small, one-proposal run]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: flat-curve-is-not-convergence, type: contrasts, why: "there, a run long enough to plateau is misread as converged; here, the exploration a run actually did, possibly one adequate proposal, is reported as it was, not as a broad search"}
---
Set a search's budget for the likely value of its exploration, with no fixed proposal count or selection-set multiple. One proposal may be adequate but does not establish a broad search, so report how much happened.

## Implementations
- sources/repos/gepa-ai__gepa.md: the GEPA skill sizes max_evals at about 15-20 times the validation set, aiming at 15-20 proposals; the default of 100 with a large validation set stops after a single proposal (unmeasured)
- sources/repos/stanfordnlp__dspy.md: every candidate is scored on the validation set, so a larger one buys fewer candidates per metric-call budget; keep it the smallest sample that still represents the target (unmeasured)

## History
- 2026-11-17 f-b127: created (verifier b127, log 17700): no held idea covers sizing a search budget; moved off flat-curve-is-not-convergence, since a one-proposal run never produces a curve to misread
- 2026-11-18 b157: refined with the DSPy repo study; statement unchanged
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md); relation why (to flat-curve-is-not-convergence) revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
