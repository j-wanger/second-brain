---
id: evaluation/6
theme: evaluation
question: How sure is a score, and how many runs and labels does it need?
principle: Report every score with its uncertainty from repeats or intervals, and correct for multiplicity or re-score on fresh runs before trusting the best of many variants.
check: 'Inspect the reported scores and the eval run configuration. PASS: every score carries an interval (Wilson or Beta-posterior below a few hundred items), every score from repeated runs also reports pass^k, a best variant chosen among several was multiplicity-corrected or re-scored on runs not used to select it, any early-stopping rule shuffles item order and has a recorded coverage check, and any subset score is labelled as a trend estimate and not used as a pass gate. PARTIAL: intervals are shown but pass^k is missing where repeats exist, the selection correction is missing, or a stop rule or subset lacks its coverage check or label. GAP: bare point scores are compared.'
status: proposed
ideas:
- small-gaps-need-intervals
- small-n-needs-exact-intervals
- report-repeat-success
- many-comparisons-inflate-the-best
- stop-repeats-on-the-decision
- judge-eval-by-signal-to-noise
- report-the-tail-beside-the-median
- surrogate-scores-cut-eval-labels
- subset-stratified-by-past-outcome
loose: []
from:
- evaluation/8
audit: passes
---
**Default:** Report every score with its uncertainty from repeats or intervals, and correct for multiplicity or re-score on fresh runs before trusting the best of many variants. Below a few hundred items use a Wilson or Beta-posterior interval; where runs are repeated, report pass^k beside the mean, and report a tail percentile beside the median for skewed time or cost. Cost cuts must leave the reported uncertainty valid: stop adding repeats on the quantity the decision uses (a comparison's outcome, not a score's precision) only with shuffled item order and a stop rule whose interval coverage you have checked; use a subset stratified by each item's past pass count only for trends, never as a gate that must catch any failure; prefer evals whose between-system spread is large against rerun noise; and correct a cheap judge with true labels on a random subset.
**Why:** On a few hundred items a gap of a few points is often noise, and on one leaderboard pass^4 sat far below pass^1. When many variants are compared, chance wins add up and the best looks better than it is. A score's precision and a comparison's outcome settle at different points, and a stop rule can end on lucky streaks or, with unshuffled items, track item difficulty; a stratified subset can still miss the full rate by several points.
**Changes when:** The comparison is paired and the systems agree on most items: a paired test can detect a smaller gap. Each item is cheap and deterministic to grade: use all items and report observed counts, since a subset saves almost nothing (inferred).

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
