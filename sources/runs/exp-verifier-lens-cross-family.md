---
type: run
id: exp-verifier-lens-cross-family
preregistered: true
tests: [union-of-checkers-catches-more, scope-model-reviewer-to-narrow-checks, independent-verifier]
feature: batch-verifier
artifacts: [review/runs/exp-verifier-lens-cross-family/]
status: planned
---
## Question
Named checks (lenses) raised a Claude verifier to 0.90 on subtle plants, beating a plain second model family on our batches (exp-verifier-cross-family), while an outside study found a mixed-model pair beat a same-model pair (cross-model-pair-union-beat-same-model-pair). Does a verifier from another family, given the same lenses, catch what the Claude lens runs missed?

## Design
- The two planted copies already scored: b150 (exp-verifier-subtle key; Claude lens runs G, H) and b160 (exp-verifier-lenses-fresh key; Claude lens runs L1, L2).
- Two runs per batch of openai-codex/gpt-6-astra through pi, read-only tools, with VERIFY.md plus the same lens text. Because pi has no shell, the diff and start index are files and "./sb find" is replaced by grep over evidence/ and concepts/ (a weaker duplicate search than the Claude runs had).
- Ceiling: the Claude lens pairs caught 19 of 20 (b150) and 20 of 20 (b160), so a pair-level gain cannot be measured here. Measured instead: astra-lens single-run catch rate against Claude-lens (0.85-0.95 per run); whether astra-lens catches the plants Claude lens runs missed (b150: 19728, missed by both; b160: 21224, 21232, 21244 missed by L1, 21245 by L2); false alarms on lines the production pass judged correct, each rechecked blind before counting.

## Prediction
Astra with lenses catches at least 0.80 per run, and at least one run catches 19728 or two of the four b160 single-run misses, with at most 1 rechecked false alarm per run. If so, a lens-equipped second family is worth a trial as verifier run 2. Wrong if astra-lens runs average under 0.80, catch none of the Claude-lens misses, or raise 2 or more rechecked false alarms in a run; then pi stays out of verification.
