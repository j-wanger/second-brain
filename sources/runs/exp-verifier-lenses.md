---
type: run
id: exp-verifier-lenses
preregistered: true
tests: [independent-verifier, union-of-checkers-catches-more, checker-sees-intent-not-code]
feature: batch-verifier
artifacts: [review/runs/exp-verifier-lenses/]
status: done
---
## Question
In exp-verifier-subtle and exp-verifier-cross-family, 4 of 20 plants escaped all six verifier runs from two model families: two dropped scope qualifiers, one attachment to a neighbouring idea, one near-duplicate outside the candidates. Do two explicit checks in the verifier brief (a scope lens and an attachment-and-duplicate lens) catch these kinds without adding false alarms?

## Design
Same planted copy of batch b150 and answer key as exp-verifier-subtle. Two Claude verifier runs (G, H) with the production VERIFY.md plus the lens text (review/runs/exp-verifier-lenses/lenses.md). Compared with runs A-D (same model, no lenses): single-run catch rate, catches among the 4 escapes, catches on the 10 support, use and retrieval plants, false alarms on lines the production pass judged correct, and the share of unplanted lines flagged.

## Prediction
Lens runs catch at least 2 of the 4 escapes on average and at least 0.80 of all plants per run (against 0.713), with at most 1 false alarm per run. Wrong if they catch fewer than 2 of the 4 on average, or raise more than 1 false alarm per run.

## Results
Run 2026-11-18; scored inline (review/runs/exp-verifier-lenses/result.json).
- Plants caught: G 17 of 20, H 19 of 20 (mean 0.90; runs without lenses 0.713). The pair G+H caught 19.
- Of the 4 plants no earlier run caught (six runs, two model families), each lens run caught 3: both dropped-scope plants (19729, 19759) and the near-duplicate (19756). Neither caught 19728 (attached to a neighbouring idea).
- False alarms on lines the production pass judged correct: G 0, H 1 (19760; H says the finding belongs on human-authors-agent-commits, which may be a real error the production pass missed). Share of unplanted lines flagged: G 0.143, H 0.232 (runs without lenses 0.18-0.21).
- Both lens runs flagged 8 unplanted lines the production pass judged correct (19718, 19721, 19751, 19763, 19764, 19766, 19786, 19791); not yet checked.

The prediction held: at least 2 of the 4 escapes per run (3 and 3), at least 0.80 per run (0.85, 0.95), at most 1 false alarm per run (0, 1).

## Limits
One batch, 20 plants from one planting model, two runs, one model family. The lens text was written after seeing the 4 escapes, so it is tuned to these kinds; a fresh planted batch is the fair test. The attachment half of the second lens did not catch its plant.

## For each idea
- checker-sees-intent-not-code: supports: naming what to check (scope qualifiers, duplicates) caught errors that a second run and a second model family did not.
- independent-verifier: supports: a verifier with explicit lenses caught 0.85-0.95 of subtle plants.
- union-of-checkers-catches-more: limits: a differently instructed checker of the same model gained more than a checker from another model family.

## Follow-up (2026-11-19)
The 9 unplanted lines the lens runs flagged were rechecked against production (log lines there are 273 higher). 7 were real errors the production verifier passed: 3 still wrong and fixed in f-b150-lens (19718 stream accuracy called private accuracy; 19760 attached to the wrong idea; 19791 the authors' caveat dropped), and 4 already fixed by the later f-b150 fix lane. 1 is correct (19721, an open owner question). So H's one "false alarm" (19760) was a real error: false alarms per lens run were 0 and 0, and the lens runs found real errors the production pass missed.

Correction (2026-11-19, from verify-b171): the 9 flagged lines are 8 real errors and 1 correct line; the 8 lines are 7 distinct items, because 19763, 19764 and 19766 are three log lines of one item. "7 real errors" above counts items.
