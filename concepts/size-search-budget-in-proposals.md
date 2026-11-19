---
name: Size a search budget by the proposals it buys, not by a default
aliases: [max evals too small, one-proposal run]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: flat-curve-is-not-convergence, type: contrasts, why: "there, a run long enough to plateau is misread as converged; here, the run stops before it searches at all"}
---
Set a self-improvement search's evaluation budget so it buys enough proposals, scaling it with the size of the selection set. A budget too small for the set stops after one proposal yet still reports a best candidate.

## Implementations
- sources/repos/gepa-ai__gepa.md: the GEPA skill sizes max_evals at about 15-20 times the validation set, aiming at 15-20 proposals; the default of 100 with a large validation set stops after a single proposal (unmeasured)
- sources/repos/stanfordnlp__dspy.md: every candidate is scored on the validation set, so a larger one buys fewer candidates per metric-call budget; keep it the smallest sample that still represents the target (unmeasured)

## History
- 2026-11-17 f-b127: created (verifier b127, log 17700): no held idea covers sizing a search budget; moved off flat-curve-is-not-convergence, since a one-proposal run never produces a curve to misread
- 2026-11-18 b157: refined with the DSPy repo study; statement unchanged
