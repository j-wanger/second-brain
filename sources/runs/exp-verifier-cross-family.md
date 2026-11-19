---
type: run
id: exp-verifier-cross-family
preregistered: true
tests: [union-of-checkers-catches-more, independent-verifier, rerun-one-checker-and-merge]
feature: dual-verifier-merge
artifacts: [scripts/exp_verifiers.py, review/runs/exp-verifier-cross-family/]
status: planned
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
