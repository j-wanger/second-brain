---
type: feature
name: "Batch measurement"
project: second-brain
status: built
implemented_in: ["scripts/measure.py", "scripts/batch.py"]
governed_by:
  - {concept: obligations-before-prohibitions, status: partial, how: "Headline is sources planned and done, outcomes and verifier verdicts; caps come second. But none lines are not judged and recall is unmeasured.", check: "./sb measure"}
  - {concept: no-weighted-composite-score, status: met, how: "No combined score in measure; each outcome and failure kind is counted on its own.", check: "./sb measure"}
  - {concept: small-gaps-need-intervals, status: partial, how: "Counts shown beside rates, but no interval on any rate, and zeros (reworded, missed) are printed bare.", check: "./sb measure"}
  - {concept: evaluate-memory-over-time, status: partial, how: "Snapshots per batch, but older decisions are never re-judged as the store grows.", check: "none"}
  - {concept: cost-beside-accuracy, status: partial, how: "rounds.jsonl records tokens spent per round; measure prints no cost beside the verdicts.", check: "none"}
  - {concept: record-harness-version, status: partial, how: "Each manifest records the brief and script hashes, but measure does not group or compare batches by harness version.", check: "none"}
---
Per-batch numbers: what was planned and done, outcomes, verifier verdicts and failure kinds, reworded sign-offs first; size limits, hierarchy and INDEX size second.

## Gaps
- obligations-before-prohibitions: none lines are not judged and recall is unmeasured.
- small-gaps-need-intervals: Counts shown beside rates, but no intervals, and no bound beside a zero.
- evaluate-memory-over-time: Snapshots per batch, but older decisions are never re-judged as the store grows.
- cost-beside-accuracy: cost lives in rounds.jsonl only, never beside accuracy.
- record-harness-version: results are not grouped by the recorded harness hashes.

## Wanted demoted ideas
- zero-count-bounds-the-rate (technique on small-gaps-need-intervals): measure prints zeros such as "+0 missed" and "0 reworded", and this technique says to print the 3/n upper bound beside each.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: added cost and harness-version ideas; obligations-before-prohibitions now partial
