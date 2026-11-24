---
type: run
id: exp-name-model-check
preregistered: true
tests: [measure-checker-on-a-panel, cheap-reviewer-tier-below-self-review]
feature: process-audits
artifacts: [review/runs/exp-name-model-check/DESIGN.md, review/runs/exp-name-model-check/cases.json, review/runs/exp-name-model-check/verdicts.json, review/runs/exp-name-model-check/score.json]
status: done
---
## Question
After a word-list check failed (exp-name-scope-check), can a model given a finding's name, statement and source quote flag names that claim more than their statement or source, well enough to run at batch close?

## Design (preregistered in DESIGN.md before any run)
193 blind cases from merged verifier verdicts: 27 positives (judged wrong for support with the name in the reason; dev 12 before b183, held-out 15 in b183-b189) and 166 negatives (judged correct; dev 110, held-out 56). Arms: Haiku and Sonnet, same prompt, 4 chunks each. Adopt if held-out recall >= 10/15 and false flags <= 6/56.

## Result
- Haiku: held-out caught 8 of 15, false flags 13 of 56; dev 7 of 12, 30 of 110.
- Sonnet: held-out caught 4 of 15, false flags 6 of 56; dev 1 of 12, 13 of 110.
- Either arm flags: 8 of 15 caught, 15 of 56 false; both arms agree: 4 of 15, 4 of 56.
- Neither arm meets the bar. Some false flags may be real overclaims the verifiers passed (e.g. "matched" for a statement's "scored close"); the label is the two-run merged verdict and is noisy, so the false-flag rate is an upper bound, but the recall shortfall stands either way.
- Limits: 15 held-out positives; one prompt; no tuning.

## Decision
Not adopted at batch close. A cheaper model catches about half of the overstated names but flags about a quarter of correct ones; a stronger model is quieter but misses most. Overstated names are best removed structurally (the name cannot say more than the statement), not detected after the fact.
