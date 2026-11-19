---
name: Build synthetic eval inputs over failure-targeted dimensions
aliases: [synthetic test queries, dimension tuples]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: error-analysis-before-evaluators, type: borrows_from, why: "the dimensions target the failures error analysis observed"}
---
Build synthetic eval inputs over dimensions chosen to target failures, not by asking a model for test queries. Unstructured generation gives generic, repetitive, happy-path cases that miss the failures that matter.

## Implementations
- sources/repos/hamelsmu__evals-skills.md: the synthetic-data skill builds tuples over failure-targeted dimensions before any query is written (unmeasured)

## History
- 2026-11-17 f-b130: created (verifier b130, log 17941): the log's store_gap said no idea covers building synthetic eval inputs, so the outcome is new; two-step-synthetic-inputs moved here from error-analysis-before-evaluators
- 2026-11-18 c: generated-instances-stay-distinct demoted to technique generated-instances-stay-distinct, attached here ('keep each new instance from copying the seed... and the other instances' is a specific check on how synthetic eval inputs are built, a choice decided by 'Build synthetic eval inputs over dimensions chosen to target failures'.)
