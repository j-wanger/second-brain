---
type: feature
name: "Batch measurement"
project: second-brain
status: built
implemented_in: ["scripts/measure.py", "scripts/batch.py", "scripts/theme_metrics.py"]
governed_by:
  - {concept: obligations-before-prohibitions, status: partial, how: "Headline is sources planned and done, outcomes and verifier verdicts; caps come second. But none lines are not judged and recall is unmeasured.", check: "./sb measure"}
  - {concept: no-weighted-composite-score, status: met, how: "No combined score in measure; each outcome and failure kind is counted on its own.", check: "./sb measure"}
  - {concept: small-gaps-need-intervals, status: met, how: "Counts beside rates everywhere; the per-batch table and the per-round cost table print each wrong-verdict rate with a 95% Wilson interval and a zero as its upper bound (0 of n, <= x%); --by-version does the same per harness version; own-run records carry exact or Wilson intervals.", check: "./sb measure"}
  - {concept: evaluate-memory-over-time, status: partial, how: "Snapshots per batch; theme_metrics adds a store-wide reading per theme (one-source ideas, contested ideas, ideas with no counter-evidence, verifier wrong rate over all batches). Older decisions are never re-judged as the store grows.", check: "./sb theme_metrics"}
  - {concept: cost-beside-accuracy, status: partial, how: "measure prints a COST table: output tokens per round beside sources, decisions, the wrong-verdict rate with its interval, tokens per source and per confirmed-correct verdict (2026-11-25: 34.8M tokens, 1,199 sources, 8,474 verdicts judged correct, 4,101 tokens per confirmed-correct verdict; wrong and unclear are not counted as correct. Historical: an earlier figure, 3,802 tokens per 'correct decision', divided by correct-or-unclear verdicts and is not comparable). Own-run records put tokens beside accuracy (exp-index-size).", check: "./sb measure"}
  - {concept: record-harness-version, status: met, how: "Each manifest records the brief and script hashes; measure --by-version groups batches by source type, VERIFY.md hash and verifier mode (one run or two merged) and measures the merge effect on the same batches.", check: "./sb measure --by-version"}
---
Per-batch numbers: what was planned and done, outcomes, verifier verdicts and failure kinds, reworded sign-offs first; size limits, hierarchy and INDEX size second.

## Gaps
- obligations-before-prohibitions: none lines are not judged and recall is unmeasured.
- evaluate-memory-over-time: Snapshots per batch, but older decisions are never re-judged as the store grows.
- cost-beside-accuracy: input tokens are not recorded, and no cheaper baseline (one run, a smaller model) is run at the same budget.

## Wanted demoted ideas
- zero-count-bounds-the-rate (technique on small-gaps-need-intervals): measure prints zeros such as "+0 missed" and "0 reworded", and this technique says to print the 3/n upper bound beside each.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: added cost and harness-version ideas; obligations-before-prohibitions now partial
- 2026-11-18 r3: updated from today's runs and process changes (theme_metrics added; intervals and cost now appear in own-run records but not in measure, so all three entries stay partial)
- 2026-11-21 r2: measure --by-version (rates by harness version with Wilson intervals; merge effect)
- 2026-11-22 r: small-gaps-need-intervals partial to met: intervals in the per-batch and cost tables
- 2026-11-22 r: cost-beside-accuracy: cost now printed beside accuracy per round; stays partial (no same-budget baseline)
