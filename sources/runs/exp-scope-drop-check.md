---
type: run
id: exp-scope-drop-check
preregistered: true
tests: [deterministic-baseline-first, measure-checker-on-a-panel]
feature: process-audits
artifacts: [review/runs/exp-scope-drop-check/scope_drop.py, review/runs/exp-scope-drop-check/sd177.txt, review/runs/exp-scope-drop-check/sd179.txt]
status: done
---
## Question
In b177 and b179 the verifiers' most common wrong verdict was a finding whose name or statement dropped a qualifier its source item carries: the model ("every Sonnet cell" stored as "every memory cell"), the tool ("any other Reticle route" as "any other route"), the measure ("retrieval" stored as "answers") or a hedge ("can shift" as "moved"). Brief wording did not stop it (b179's brief warned about it; 5 of its 9 wrongs were this). Can code that compares each new finding's name and statement with its own source item flag these before a verifier runs?

## Design (written before the check exists)
- Check: for each attach or new line that created a finding, take the source note item (heading, excerpts, limits) and the finding's name and statement at the batch commit. Flag when the source item has a marker that neither name nor statement keeps: (a) a model-family word (Sonnet, Haiku, Opus, GPT, Gemini, Qwen, Llama, Claude and the like) while the statement uses a universal ("every", "all", "any", "only", "never", "always") or names no model; (b) a hedge in the source's heading or quote ("can", "could", "may", "might", "up to", "not significant", "suggest") absent from the statement; (c) a measure word in the source heading (retrieval, recall, precision, latency, tokens, cost) absent from both name and statement.
- Positives (scope-drop wrongs by merged verdicts): b177 log 23094, 23118, 23128; b179 log 23149, 23156, 23163, 23176, 23201 (8). Other wrongs (placement, contradiction, grouping, hedge on the wrong number) are excluded from both sets. Negatives: every line both batches' merged verdicts call correct.
- Adopt as a lint warning on new findings if it flags 5 or more of the 8 positives with at most 15% of the negatives flagged. Otherwise record the result and do not adopt. The positives were seen while designing the markers, so a pass is weak evidence; a held-out check on b180's verdicts follows if it passes.

## Prediction
4 to 6 of 8 positives flagged; 10% to 25% of negatives flagged (statements legitimately drop repository names and keep scope in the Sources line).

## Results (2026-11-23)
- As preregistered: 6 of 8 positives flagged (inside the predicted 4-6), but 37 of 78 correct lines flagged (47%, above the predicted 10-25% and far above the 15% bar). Not adopted.
- All 37 false flags involve the model rule (one also the hedge rule): correct statements routinely leave the model to the Sources line, since a finding about one run names its setup there. A dropped model name alone does not separate an overreaching statement from a normal one.
- Missed: 23118 (the source heading says "recall" but the statement's "lost" carries the overreach) and 23201 ("Reticle route" to "route": a tool name, which the check does not track because statements drop repository names by design).
- Exploratory, not preregistered: requiring a universal word ("every", "only", ...) in the name or statement alongside a dropped model name flags 3 of 8 positives and 13 of 78 negatives (17%): fewer false flags, but it catches fewer than half and is still above the 15% bar. Not adopted either.

## Limits
Two batches from one lens, 8 positives: the catch rate's interval is wide. The positives were seen while designing the markers, which favours the check, and it still failed.

## For each idea
- deterministic-baseline-first: mixed: the code baseline was tried before adding a model step, and it does not separate the failure; this failure needs a reader of the claim, as the overstatement check also found (exp-overstate-check).
- measure-checker-on-a-panel: supports: measured on known wrong and correct lines, the check's 47% false-flag rate would have been invisible from its 6-of-8 catch rate alone.

## History
- 2026-11-23: preregistered, run and written
