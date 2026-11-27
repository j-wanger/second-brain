---
name: "Build synthetic eval inputs over chosen dimensions"
aliases: [synthetic test queries, dimension tuples]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "error-analysis-before-evaluators", type: "borrows_from", why: "observed failures are one source of the dimensions, beside requirements and boundaries real records do not cover"}
---
Build synthetic eval inputs over meaningful dimensions, boundaries and combinations that real records do not cover, and check their realism and expected outcomes. A model can help draft them.

## Implementations
- sources/repos/hamelsmu__evals-skills.md: the synthetic-data skill builds tuples over failure-targeted dimensions before any query is written (unmeasured)

## History
- 2026-11-17 f-b130: created (verifier b130, log 17941): the log's store_gap said no idea covers building synthetic eval inputs, so the outcome is new; two-step-synthetic-inputs moved here from error-analysis-before-evaluators
- 2026-11-18 c: generated-instances-stay-distinct demoted to technique generated-instances-stay-distinct, attached here ('keep each new instance from copying the seed... and the other instances' is a specific check on how synthetic eval inputs are built, a choice decided by 'Build synthetic eval inputs over dimensions chosen to target failures'.)
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-idea-rewordings-2026-11-26.md); relation why (to error-analysis-before-evaluators) revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-metadata-2026-11-26.json); Atlas recording at the evaluation theme closeout.
