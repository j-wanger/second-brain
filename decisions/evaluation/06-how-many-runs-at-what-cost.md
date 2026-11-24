---
id: evaluation/6
theme: evaluation
question: How many runs, at what cost
status: proposed
ideas:
- cost-beside-accuracy
- judge-eval-by-signal-to-noise
- many-comparisons-inflate-the-best
- report-repeat-success
- report-the-tail-beside-the-median
- small-gaps-need-intervals
- small-n-needs-exact-intervals
- stop-repeats-on-the-decision
- subset-stratified-by-past-outcome
---
**Default:** Report the spread with each score, from repeats or intervals [[small-gaps-need-intervals]]; below a few hundred items use a Wilson or Beta-posterior interval [[small-n-needs-exact-intervals]]. Run each task several times and report the chance all k tries succeed beside the mean [[report-repeat-success]]. When many variants are compared, the best looks better than it is, and a test sized for one comparison does not cover it [[many-comparisons-inflate-the-best]]. Report cost beside accuracy and compare with simple baselines on the same budget [[cost-beside-accuracy]], under one run setup, since cache hits varied with concurrency [[first-call-cache-hits-varied-by-concurrency]]; judge a change to one part by the whole run's time, calls and cost [[judge-part-changes-by-whole-run]]. Stop repeating on what the result is used for, since a score's precision and a comparison's outcome settle at different points [[stop-repeats-on-the-decision]].
**Why:** On a few hundred items a gap of a few points is often noise; a mean hides an agent that solves a task only sometimes [[leaderboard-pass4-far-below-pass1]]; a higher score may come only from more calls.
**Changes when:** the comparison is paired and the systems agree on most items. A paired test can then detect a smaller gap [[agreement-sets-paired-power]].

## History
- 2026-11-23: extracted verbatim from themes/evaluation.md section 6; ideas placed by the principles dry run (review/principles/)
