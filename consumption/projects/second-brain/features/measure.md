---
type: feature
name: "Batch measurement"
project: second-brain
status: built
implemented_in: ["scripts/measure.py", "scripts/batch.py", "scripts/theme_metrics.py"]
governed_by:
  - {concept: obligations-before-prohibitions, status: partial, how: "Headline is sources planned and done, outcomes and verifier verdicts; caps come second. But none lines are not judged and recall is unmeasured.", check: "./sb measure"}
  - {concept: no-weighted-composite-score, status: met, how: "No combined score in measure; each outcome and failure kind is counted on its own.", check: "./sb measure"}
  - {concept: small-gaps-need-intervals, status: partial, how: "Counts shown beside rates; own-run records carry exact or Wilson intervals (exp-verifier-subtle), but measure prints no interval on any rate, and zeros (reworded, missed) are printed bare.", check: "./sb measure"}
  - {concept: evaluate-memory-over-time, status: partial, how: "Snapshots per batch; theme_metrics adds a store-wide reading per theme (one-source ideas, contested ideas, ideas with no counter-evidence, verifier wrong rate over all batches). Older decisions are never re-judged as the store grows.", check: "./sb theme_metrics"}
  - {concept: cost-beside-accuracy, status: partial, how: "rounds.jsonl records tokens spent per round, and own-run records put tokens beside accuracy (exp-index-size: 7% fewer tokens at 3 more expected outcomes); measure prints no cost beside the verdicts.", check: "sources/runs/exp-index-size.md"}
  - {concept: record-harness-version, status: partial, how: "Each manifest records the brief and script hashes, but measure does not group or compare batches by harness version.", check: "none"}
---
Per-batch numbers: what was planned and done, outcomes, verifier verdicts and failure kinds, reworded sign-offs first; size limits, hierarchy and INDEX size second.

## Gaps
- obligations-before-prohibitions: none lines are not judged and recall is unmeasured.
- small-gaps-need-intervals: Counts shown beside rates, but no intervals in measure (only in run records), and no bound beside a zero.
- evaluate-memory-over-time: Snapshots per batch, but older decisions are never re-judged as the store grows.
- cost-beside-accuracy: cost sits beside accuracy only in run records, never in measure.
- record-harness-version: results are not grouped by the recorded harness hashes.

## Wanted demoted ideas
- zero-count-bounds-the-rate (technique on small-gaps-need-intervals): measure prints zeros such as "+0 missed" and "0 reworded", and this technique says to print the 3/n upper bound beside each.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: added cost and harness-version ideas; obligations-before-prohibitions now partial
- 2026-11-18 r3: updated from today's runs and process changes (theme_metrics added; intervals and cost now appear in own-run records but not in measure, so all three entries stay partial)
