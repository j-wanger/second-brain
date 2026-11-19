---
type: run
id: exp-verifier-lenses-fresh
preregistered: true
tests: [independent-verifier, checker-sees-intent-not-code]
feature: batch-verifier
artifacts: [review/runs/exp-verifier-lenses-fresh/]
status: done
---
## Question
exp-verifier-lenses found that two explicit checks (scope; attachment and duplicate) raised subtle-plant catches from 0.713 to 0.90, but the lens text was written after seeing that batch's misses. On a fresh batch with fresh plants, do the lenses still beat the plain verifier?

## Design
- Store copy at the b160 ingest commit (a repo-study batch none of the lens work looked at). 20 subtle plants by a Sonnet planting agent, same rules and kind mix as exp-verifier-subtle (support 5, use 5, kind 3, wording 4, retrieval 3), only on the 53 b160 lines the production verifiers judged correct (matched by concept and action; 32 lines they judged wrong are excluded). The planter does not see the lens text.
- Two plain runs (P1, P2: the copy's VERIFY.md as of b160, no lenses) and two lens runs (L1, L2: the same plus review/runs/exp-verifier-lenses/lenses.md), same model.
- Scored: plants caught per run (wrong or unclear on a planted line); per kind; false alarms (wrong on an unplanted line the production pass judged correct), each one rechecked before it is counted, as in exp-verifier-lenses.

## Prediction
Lens runs catch at least 0.10 more of the plants than plain runs (mean of two against mean of two), and the support and retrieval plants account for most of the gain. At most 1 rechecked false alarm per lens run. Wrong if the gain is under 0.10 or a lens run has 2 or more rechecked false alarms.

## Results
Run 2026-11-19; scored inline (review/runs/exp-verifier-lenses-fresh/result.json).
- Plants caught: plain P1 13, P2 14 (mean 0.675); lens L1 17, L2 19 (mean 0.90). Gain 0.225. Pairs: plain 15 of 20, lens 20 of 20.
- By kind, plain then lens (sums over two runs): support 5 vs 8, retrieval 1 vs 6, use 7 vs 8, kind 6 vs 6, wording 8 vs 8. 8 of the 9 extra catches are support or retrieval plants.
- Flags on unplanted lines the production pass judged correct: plain 0 and 0; lens 1 (21176) and 2 (21170, 21176). Rechecked by a blind agent that did not know which arm flagged them: 21170 is a real error (the item endorses what the store already files as a case to avoid under answers-code-reads-go-through-typed-tools); 21176 is a false alarm (a setup condition kept on the Sources line is not a support failure). Rechecked false alarms: 1 per lens run.
- Share of unplanted correct lines flagged: plain 0.06 and 0.03; lens 0.12 and 0.12.

The prediction held: gain 0.225 (at least 0.10), mostly support and retrieval, and 1 rechecked false alarm per lens run (at most 1).

## Limits
One batch, 20 plants from one planting model, two runs per arm, one model family. The lens runs (and one plain run) split their work across sub-agents, a difference the brief did not control. The scope lens over-flags setup conditions; its text should say a qualifier matters when dropping it widens what the claim covers. The plain verifier's own retrieval check is weak (1 of 6), so the lens gain on retrieval is partly a check the plain brief lacks rather than a better reader.

## For each idea
- checker-sees-intent-not-code: supports: on a fresh batch, naming the checks raised catches from 0.675 to 0.90 with 1 false alarm per run.
- independent-verifier: supports: the gain replicated on a batch the lens text was not written from.
