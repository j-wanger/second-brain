---
type: run
id: exp-verifier-lens-cross-family
preregistered: true
tests: [union-of-checkers-catches-more, scope-model-reviewer-to-narrow-checks, independent-verifier]
feature: batch-verifier
artifacts: [review/runs/exp-verifier-lens-cross-family/]
status: done
---
## Question
Named checks (lenses) raised a Claude verifier to 0.90 on subtle plants, beating a plain second model family on our batches (exp-verifier-cross-family), while an outside study found a mixed-model pair beat a same-model pair (cross-model-pair-union-beat-same-model-pair). Does a verifier from another family, given the same lenses, catch what the Claude lens runs missed?

## Design
- The two planted copies already scored: b150 (exp-verifier-subtle key; Claude lens runs G, H) and b160 (exp-verifier-lenses-fresh key; Claude lens runs L1, L2).
- Two runs per batch of openai-codex/gpt-6-astra through pi, read-only tools, with VERIFY.md plus the same lens text. Because pi has no shell, the diff and start index are files and "./sb find" is replaced by grep over evidence/ and concepts/ (a weaker duplicate search than the Claude runs had).
- Ceiling: the Claude lens pairs caught 19 of 20 (b150) and 20 of 20 (b160), so a pair-level gain cannot be measured here. Measured instead: astra-lens single-run catch rate against Claude-lens (0.85-0.95 per run); whether astra-lens catches the plants Claude lens runs missed (b150: 19728, missed by both; b160: 21224, 21232, 21244 missed by L1, 21245 by L2); false alarms on lines the production pass judged correct, each rechecked blind before counting.

## Prediction
Astra with lenses catches at least 0.80 per run, and at least one run catches 19728 or two of the four b160 single-run misses, with at most 1 rechecked false alarm per run. If so, a lens-equipped second family is worth a trial as verifier run 2. Wrong if astra-lens runs average under 0.80, catch none of the Claude-lens misses, or raise 2 or more rechecked false alarms in a run; then pi stays out of verification.

## Results
Run 2026-11-19; scored by scripts/exp_verifiers.py per batch folder and the blind recheck (review/runs/exp-verifier-lens-cross-family/result.json, recheck.json).
- Plants caught by astra with lenses: b150 17 and 16, b160 16 and 14 of 20 (mean 0.79). Claude with lenses: 17 and 19 on each batch (mean 0.90).
- Plants the Claude lens runs missed: astra caught 19728 on b150 (both runs; no Claude run, plain or lens, ever caught it) and 21224, 21232, 21245 on b160 (3 of the 4 single-run misses). Every Claude-lens + astra-lens pair caught 18 to 20.
- Flags on unplanted lines the production pass judged correct: 8, 7, 6 and 6 per astra run. A blind recheck (16 distinct lines) upheld 3 and rejected 13. Rechecked false alarms per run: 8, 6, 4, 4 (Claude lens runs: 0, 0, 1, 1). Most rejected flags were scope-lens flags on qualifiers already kept on the Sources line.
- The 3 upheld flags are real production errors the Claude passes missed (b150 19731; b160 21168, 21174).

The prediction was wrong: the mean catch rate is 0.79 (under 0.80) and rechecked false alarms run 4 to 8 per run (over 1). The catch-the-misses clause held. Under the preregistered rule, pi stays out of verification.

## Limits
Two batches, two runs each, one planting model; the Claude lens runs these are compared with had ./sb find while astra had grep only, so the duplicate lens was weaker for astra; the brief differs (files instead of git). The pair ceiling (19-20 of 20) prevents measuring a pair gain. The pattern (more coverage, much lower precision) suggests astra as an extra finder whose flags a cheap recheck filters; that was not tested.

## For each idea
- union-of-checkers-catches-more: mixed: a lens-equipped verifier from another family caught plants the same-family lens runs missed, at 4-8 false alarms per run.
- scope-model-reviewer-to-narrow-checks: limits: the same named checks gave a different model family far lower precision; the checks' wording is tuned to one model.
