---
type: run
id: run-consolidation-govcheck
preregistered: false
tests: [union-of-checkers-catches-more, check-the-scoring-instrument, independent-verifier]
feature: govcheck
artifacts: [review/consolidation/plan.json, review/consolidation2/plan.json, review/consolidation2/govcheck.json, review/second-brain-map2.json, review/nana-pi-map2.json]
status: done
---
## Question
When agents judge which ideas are redundant or below the governing level, how much do two independent verifiers prune, and do two independent mappers agree on which ideas govern a project's features?

## Design
Pass 1 (admission test parts 1 to 3) and pass 2 (part 4, governing level): one proposer per group of about 50 ideas, two verifiers per group, a change applied only if both verifiers accepted it. Then two mappers each listed the ideas governing each feature of two projects (nana-pi, 15 features from its code; second-brain, 25 features); the second second-brain mapper saw only names and descriptions. Agreement is the mean Jaccard overlap per feature. Not preregistered.

## Results
- Pass 1: 413 ideas judged, 86 changes proposed, 54 accepted by both verifiers, 32 rejected.
- Pass 2: 361 ideas judged, 98 changes proposed, 53 accepted, 45 rejected.
- Mapper agreement: 0.57 on nana-pi, 0.33 on second-brain (0.42 over 40 features).
- Ideas cited by any feature after both passes: 135.

## Limits
The nana-pi second mapper saw idea names in each feature's Gaps section, so its 0.57 overstates independent agreement. Proposers and verifiers share one model. A first govcheck before second-brain was re-modelled is not reproducible from saved files.

## For each idea
- union-of-checkers-catches-more: no decision: two mappers each missed about half of what the other cited, so their union covers more, but no ground truth says which citations are right.
- check-the-scoring-instrument: supports: measuring mapper agreement showed one mapping is too noisy (0.33 to 0.57) to demote ideas by "uncited" alone.
- independent-verifier: supports: two verifiers rejected 77 of 184 proposed changes across both passes.
