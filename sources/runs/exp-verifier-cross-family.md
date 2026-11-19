---
type: run
id: exp-verifier-cross-family
preregistered: true
tests: [union-of-checkers-catches-more, independent-verifier, rerun-one-checker-and-merge]
feature: dual-verifier-merge
artifacts: [scripts/exp_verifiers.py, review/runs/exp-verifier-cross-family/]
status: done
---
## Question
exp-verifier-subtle found that merging two runs of the same model catches 0.062 more subtle errors than one run, and 4 of 20 plants escaped all four runs. Does a verifier from another model family (GPT-6 astra through pi) catch different errors, so that a cross-family pair beats a same-family pair?

## Design
- The same planted store copy and answer key as exp-verifier-subtle (batch b150, 20 subtle plants, review/runs/exp-verifier-subtle/key.json), the same VERIFY.md.
- Two runs (E, F) of openai-codex/gpt-6-astra through pi, read-only tools, default thinking level. Because pi has no shell, the batch diff and the start-commit INDEX.md are given as files instead of git commands; the brief is otherwise VERIFY.md (review/runs/exp-verifier-cross-family/pi-verifier-brief.md).
- Scored by scripts/exp_verifiers.py against the four Claude runs A-D: single-run catch rate for E and F; mean catch rate of the 8 cross-family pairs (one of A-D with one of E-F) against the 6 same-family Claude pairs (0.775); plants caught by E or F among the 4 no Claude run caught; false alarms on lines the production pass judged correct.

## Prediction
A GPT run alone catches 0.50 to 0.85 of the plants. The mean cross-family pair catches at least 0.05 more than the mean same-family pair (at least 0.825). E or F catches at least 1 of the 4 plants no Claude run caught. Wrong if the cross-family gain is under 0.05 or neither GPT run catches any of the 4.

Amended before any result (2026-11-18): the owner chose gpt-6-astra instead of gpt-5.6-sol; the two sol runs were stopped unfinished and are not scored.

## Results
Run 2026-11-18; scored by inline script (review/runs/exp-verifier-cross-family/result.json; runs A-D copied from exp-verifier-subtle).
- Planted errors caught by one run: GPT-6 astra 13 and 14 of 20 (mean 0.675); the Claude runs 16, 15, 13 and 13 (mean 0.713).
- Pairs: cross-family (8 pairs) 0.787; same-family Claude (6 pairs) 0.775; the two astra runs together 0.70. Cross-family gain over same-family: 0.012.
- The 4 plants no Claude run caught (19728, 19729, 19756, 19759) were caught by neither astra run either.
- Astra missed two use plants that all four Claude runs caught (a wrongly added "bound:" marker, 19761; a dropped "case to avoid" marker, 19783, missed by E), and caught a retrieval plant two Claude runs missed (19748).
- False alarms on lines the production pass judged correct: astra 1 and 2, Claude 0 each; per cross-family pair 1.5, per Claude pair 0. Share of unplanted lines flagged: astra 0.268 and 0.286, Claude 0.18-0.21.

The prediction was wrong: the cross-family gain (0.012) is under 0.05, and neither astra run caught any of the 4 plants every Claude run missed. The single-run rate (0.675) was inside the predicted 0.50-0.85.

## Limits
One batch, 20 plants from one planting model (Sonnet). Two astra runs at the default thinking level, with the diff and start index given as files instead of git. Nobody has checked that the 4 plants all six runs missed are errors a verifier could see from the store and sources; if they are not, the ceiling here is 16 of 20, not 20. The plant mix (wording and kind plants are caught by every run) caps the room for any gain.

## For each idea
- union-of-checkers-catches-more: limits: a second checker from another model family added 0.012 to a pair's catch rate on subtle errors, no more than a second run of the same model, and raised false alarms.
- independent-verifier: supports: a verifier from another family caught 0.65-0.70 of subtle errors, close to the same-family rate.
- rerun-one-checker-and-merge: no decision.
