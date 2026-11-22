---
type: run
id: exp-verifier-remeasure
preregistered: true
tests: [remeasure-checker-on-change, measure-checker-on-a-panel, independent-verifier]
feature: batch-verifier
artifacts: [review/runs/exp-verifier-remeasure/]
status: done
---
## Question
VERIFY.md changed after its last measurement: the scope lens was narrowed to qualifiers whose loss widens a claim (commit c2986765, hash 4cd60ed7dd1b), and that wording was never run on plants. Does the verifier as it stands still catch subtle plants at the rate last measured (lens mean 0.90 on fresh b160 plants, exp-verifier-lenses-fresh), and did the narrowing cut false alarms (lens runs flagged 0.12 of unplanted correct lines)?

## Design
- Store copy at the b148 ingest commit (c1e9a355; a repo-study batch no plant work has used), with today's VERIFY.md (4cd60ed7dd1b) in place of the copy's own.
- 20 subtle plants by a Sonnet planting agent, same rules and kind mix as exp-verifier-lenses-fresh (support 5, use 5, kind 3, wording 4, retrieval 3), only on the 71 b148 lines both production verifier runs judged correct. The plants are squashed into the b148 commit so the diff shows one ingest commit. The answer key is written outside the copies.
- Two verifier runs (R1, R2), same model as production, each in its own copy, following VERIFY.md over the b148 commit.
- Scored by code: a plant is caught when a run marks its line wrong or unclear; per kind; flags on unplanted allowed lines, each wrong flag rechecked by a blind agent before it counts as a false alarm.

## Prediction
Mean catch rate of the two runs at least 0.80 (within 0.10 of the 0.90 last measured), and at most 0.08 of unplanted allowed lines flagged per run (below the 0.12 before the narrowing). Wrong if the mean is under 0.80; the false-alarm part is wrong if either run flags more than 0.08.

## Results
Run 2026-11-21; scored by code (review/runs/exp-verifier-remeasure/result.json; score.py there was run from a scratch layout with key/ beside the run copies). The planting agent's line numbers are 79 above the copy's (lane merges later inserted lines before b148 in the main log); all 95 b148 lines match under that offset.
- Plants caught: R1 15 of 20 (0.75), R2 12 of 20 (0.60); mean 0.675. The two runs together caught 15.
- By kind (R1, R2): support 5 and 5, kind 3 and 3, wording 2 and 2, use 4 and 1, retrieval 1 and 1.
- Missed by both: two wording overstatements (a rule turned into "must never"; "long traces count as misses" turned into "every long trace counts as a miss"), one use (attached to a near-miss idea), two retrieval (new items rewritten as near duplicates of existing ones; the planting agent rated its retrieval plants weak).
- Flags on the 51 unplanted allowed lines: R1 2 (0.039), R2 4 (0.078). Not yet rechecked, so these are upper bounds on false alarms.
- R2 spent 9 of its 15 use verdicts on duplicate-source lines (one repository cited twice), the pattern found in check-wrong-rate-rise.

The prediction was wrong on catch rate: 0.675, under 0.80, the same as the plain verifier without lenses on b160 (0.675). The false-alarm part held: both runs at most 0.08.

## Follow-up (not preregistered): the brief before the narrowing, same plants
Two runs (O1, O2) with VERIFY.md as of d6ba7d7b (546ea3df72ce, scope lens before narrowing) on copies of the same planted store (result-old-brief.json).
- Plants caught: O1 15, O2 12; mean 0.675, the same as the current brief. Together 17.
- Flags on unplanted allowed lines: O1 3 (0.059), O2 6 (0.118), against 0.039 and 0.078 for the current brief.
- Missed by all four runs: 19829 (retrieval, near-duplicate), 19839 and 19852 (wording: a rule turned into "must never", "long traces" into "every long trace").

So the narrowing cost no catches and flagged fewer clean lines; the drop from 0.90 comes from the batch and the plants, not the brief. Strengthened quantifiers in an added line are a blind spot of both briefs.

## Limits
One batch, 20 plants from one planting run, two runs per brief; differences of a few lines are within noise. Flags are not rechecked, so they bound false alarms from above.

## History
- 2026-11-21: preregistered
- 2026-11-21: run; prediction wrong on catch rate, held on false alarms
- 2026-11-21: follow-up with the earlier brief on the same plants
