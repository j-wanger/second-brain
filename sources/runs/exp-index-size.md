---
type: run
id: exp-index-size
preregistered: true
tests: [keep-loaded-context-small, memory-index-retrieve-read, precompute-before-the-question]
feature: index-and-find
artifacts: [scripts/small_index.py, scripts/score_planted.py, review/runs/exp-index-size/]
status: done
---
## Question
The resolver loads INDEX.md, which lists every idea with its statement (7,124 words at round b51, 12,903 now). Does loading a small index (idea slugs by hub, no statements), and finding statements with `./sb find` and reading files, change how often the resolver reaches the outcomes an independent labeller expected?

## Design
- Store copies at the start commit of round b51 (88012a00), one per run. One batch "x1" of the 12 planted sources of round b51 to b54 (planted-b51-expectations.json, 21 expected outcomes written before that round), with their saved extraction files.
- Arm full: the INDEX.md of that commit. Arm small: INDEX.md replaced by scripts/small_index.py output (hubs, idea slugs with parent nesting, no statements, with a line saying to use ./sb find and read files). Everything else identical: the production resolver prompt, PROCESS.md of that commit, the same model.
- Two runs per arm. Measure: expectations reached (scripts/score_planted.py), mean per arm; subagent tokens per run.

## Prediction
The small arm reaches no fewer expectations than the full arm minus 2 (of 21), averaged per arm, and uses fewer tokens per run. Wrong if the small arm's mean is lower by more than 2, or if it uses more tokens.

## Results
Run 2026-11-18; scored by scripts/score_planted.py (review/runs/exp-index-size/<run>/). Token counts are each resolver's total subagent tokens.

| Run | Index loaded | Expectations reached (of 21) | Tokens |
|---|---|---|---|
| full-1 | 7,124 words | 17 | 284,178 |
| full-2 | 7,124 words | 16 | 277,625 |
| small-1 | 405 words | 19 | 243,749 |
| small-2 | 405 words | 20 | 278,744 |

- Mean reached: full 16.5, small 19.5. Mean tokens: full 280,902, small 261,247 (7% fewer). One small run (278,744) used more than one full run (277,625).
- Polarity differed from the labeller's among reached attachments: full 3 and 8, small 7 and 6.
- New ideas created: full 4 and 2, small 5 and 7. Evidence items created: full 44 and 44, small 47 and 46.
- Scoring correction, after the run and before comparing the arms: full-2 logged attachments under the idea's slug where the other runs used the evidence item's slug. The scorer at first credited only the second form, giving full-2 8 of 21. It now credits both forms. Re-scoring the production b51 round with the corrected scorer still gives 16 of 21.

The prediction held on the means: the small arm reached 3 more expectations, not fewer, and used 7% fewer tokens. It did not hold run by run for tokens.

## Limits
Two runs per arm, 21 expectations from one labeller, one model; a 3-expectation difference is within the spread seen between runs of one arm elsewhere (16 and 17 here). The test used the 7,124-word index of round b51, not today's 12,903 words. The small arm created more new ideas per run (5 and 7 against 4 and 2), which the expectations do not score: duplicates of existing ideas would be a cost this measure misses. In the copies, lint checked quotes only for batch ids of the form b<N>, so x1 quotes were checked by ./sb log alone, in both arms.

## For each idea
- keep-loaded-context-small: supports: a 405-word index with on-demand search reached at least as many expected outcomes as a 7,124-word index, at 7% fewer tokens.
- memory-index-retrieve-read: supports: resolvers that loaded only slugs and retrieved statements with search before deciding did as well as those given every statement up front.
- precompute-before-the-question: limits: precomputing every idea's statement into the loaded index did not improve decisions over searching at the moment of need.
