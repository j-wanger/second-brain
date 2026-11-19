---
type: run
id: exp-verifier-lenses-fresh
preregistered: true
tests: [independent-verifier, checker-sees-intent-not-code]
feature: batch-verifier
artifacts: [review/runs/exp-verifier-lenses-fresh/]
status: planned
---
## Question
exp-verifier-lenses found that two explicit checks (scope; attachment and duplicate) raised subtle-plant catches from 0.713 to 0.90, but the lens text was written after seeing that batch's misses. On a fresh batch with fresh plants, do the lenses still beat the plain verifier?

## Design
- Store copy at the b160 ingest commit (a repo-study batch none of the lens work looked at). 20 subtle plants by a Sonnet planting agent, same rules and kind mix as exp-verifier-subtle (support 5, use 5, kind 3, wording 4, retrieval 3), only on the 53 b160 lines the production verifiers judged correct (matched by concept and action; 32 lines they judged wrong are excluded). The planter does not see the lens text.
- Two plain runs (P1, P2: the copy's VERIFY.md as of b160, no lenses) and two lens runs (L1, L2: the same plus review/runs/exp-verifier-lenses/lenses.md), same model.
- Scored: plants caught per run (wrong or unclear on a planted line); per kind; false alarms (wrong on an unplanted line the production pass judged correct), each one rechecked before it is counted, as in exp-verifier-lenses.

## Prediction
Lens runs catch at least 0.10 more of the plants than plain runs (mean of two against mean of two), and the support and retrieval plants account for most of the gain. At most 1 rechecked false alarm per lens run. Wrong if the gain is under 0.10 or a lens run has 2 or more rechecked false alarms.
