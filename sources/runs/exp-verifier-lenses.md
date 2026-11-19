---
type: run
id: exp-verifier-lenses
preregistered: true
tests: [independent-verifier, union-of-checkers-catches-more, checker-sees-intent-not-code]
feature: batch-verifier
artifacts: [review/runs/exp-verifier-lenses/]
status: planned
---
## Question
In exp-verifier-subtle and exp-verifier-cross-family, 4 of 20 plants escaped all six verifier runs from two model families: two dropped scope qualifiers, one attachment to a neighbouring idea, one near-duplicate outside the candidates. Do two explicit checks in the verifier brief (a scope lens and an attachment-and-duplicate lens) catch these kinds without adding false alarms?

## Design
Same planted copy of batch b150 and answer key as exp-verifier-subtle. Two Claude verifier runs (G, H) with the production VERIFY.md plus the lens text (review/runs/exp-verifier-lenses/lenses.md). Compared with runs A-D (same model, no lenses): single-run catch rate, catches among the 4 escapes, catches on the 10 support, use and retrieval plants, false alarms on lines the production pass judged correct, and the share of unplanted lines flagged.

## Prediction
Lens runs catch at least 2 of the 4 escapes on average and at least 0.80 of all plants per run (against 0.713), with at most 1 false alarm per run. Wrong if they catch fewer than 2 of the 4 on average, or raise more than 1 false alarm per run.
