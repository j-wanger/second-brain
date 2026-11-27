# evaluation/6: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md (owner answer "Agreed"). Signed ideas go through ./sb propose and owner acceptance at the evaluation theme closeout; unsigned ones are direct statement edits with History then. Signed records, all 50 live decision bundles and the agreement cache are unchanged now. Metadata fields are in review/evaluation-6-metadata-2026-11-27.json only (not repeated here).

## small-gaps-need-intervals (principle; signed 2026-11-18T14:49:29.404Z)
- Conflict: its statement requires spread with each score; evaluation/6 reports uncertainty where the claim needs it, not on every number, and allows an exact check of a fixed artifact or a labelled exploratory result without an interval.
- Current (40 words): "Run repeats or compute intervals and report the spread with each score. On a few hundred items, gaps of a few points are often noise unless the systems agree on nearly all items, and a ranking without spread cannot tell."
- Draft (33 words): "Where a ranking or claim needs it, report uncertainty suited to the claim, from repeats or intervals over the relevant units. Small gaps can be noise, especially when systems disagree on many items."
- Display name: "Report claim-appropriate spread before ranking" (slug kept; current "Report run-to-run spread before ranking").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## small-n-needs-exact-intervals (principle; signed 2026-11-16T21:08:25.973Z)
- Conflict: its statement prescribes Wilson or Beta-posterior intervals; evaluation/6 requires a method fitting the metric, sample size and procedure, with assumptions disclosed and no automatic preference for a named method.
- Current (34 words): "Applied to evals of fewer than a few hundred items: mean plus or minus 1.96 standard errors is too narrow and collapses at 0 or N successes. Use a Wilson or Beta-posterior interval instead."
- Draft (40 words): "Applied to small evals of binary outcomes: mean plus or minus 1.96 standard errors can be too narrow, especially at zero or full success. Choose a method fitting the metric, dependence and stopping, such as Wilson or Beta-posterior, stating assumptions."
- Display name: "Small evals need intervals that fit the data, with assumptions stated" (slug kept; current "Small evals need intervals that hold at small N").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## report-repeat-success (principle; signed 2026-11-16T21:07:25.658Z)
- Conflict: its statement requires running each task several times and reporting the chance all k tries succeed; evaluation/6 examines consistency where reliable repeat performance matters, distinguishes retries from consistency with costs included, and requires no all-runs score everywhere.
- Current (31 words): "A mean success rate hides whether an agent solves the same task every time. Run each task several times and report the chance that all k tries succeed beside the mean."
- Draft (34 words): "A mean success rate hides whether an agent solves the same task every time. Where consistent performance matters, report per-task variation or repeated success with retry costs, stating trial counts, shared state and dependence."
- Display name: "Report repeat success where consistency matters" (slug kept; current "Report whether an agent solves the same task every time").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## judge-eval-by-signal-to-noise (principle; read)
- Conflict: its statement raises the ratio by dropping noisy items; evaluation/6 keeps important rare and difficult cases rather than removing them to clean rankings, and the preread bounds its source to pretraining checkpoints.
- Current (37 words): "Applied to choosing an eval: whether it can rank options depends on the spread between compared systems divided by one system's rerun noise. Neither alone predicts it; raise the ratio by dropping noisy items or scoring continuously."
- Draft (35 words): "Applied to choosing an eval to distinguish options: assess relevant differences against measurement variation. Improve useful signal without discarding important cases or changing the outcome measured; all-pass regression or safety checks can serve their purpose."
- Display name: "Judge an eval's power to distinguish options by spread against rerun noise" (slug kept; current "An eval decides only if spread between systems beats rerun noise").
- Path: direct statement edit with History at the evaluation theme closeout; its READ record (2026-11-16T21:01:53.375Z) and override preserved exactly, with no proposal or invented agreement.

## report-the-tail-beside-the-median (principle; no direct record)
- Conflict: its statement requires a tail percentile and tail share beside the median and says the tail is what people complain about; evaluation/6 shows the distribution details relevant to users and budgets, requires no particular percentile everywhere, and keeps unfinished work visible.
- Current (36 words): "When durations or costs are skewed, report a tail percentile and the tail's share of the total beside the median. A median-only target hides where most time goes, and the tail is what people complain about."
- Draft (29 words): "When durations or costs are skewed and slow cases matter to users or budgets, choose summaries and distribution details for that use, including consequential slow cases and unfinished work."
- Display name: "Report the slow tail where it matters" (slug kept; current "Report the slow tail beside the median").
- Path: direct statement edit with History at the evaluation theme closeout.

## subset-stratified-by-past-outcome (process; no direct record)
- Conflict: its statement prefers past-pass-count strata over random or repository sampling and limits subsets to trends; evaluation/6 lets a justified sample support a rate decision, never an every-case claim, and requires checking its accuracy and coverage for the intended use.
- Current (39 words): "To estimate a full benchmark's rate from a small subset across reruns, stratify items by their past pass count, not at random or by repository. Even a good subset can miss by several points, so use it for trends."
- Draft (40 words): "To estimate a full benchmark's rate from a small subset across reruns, stratifying items by past pass count is one option. Check its accuracy for the intended use; it can support rate decisions, never claims that every required case passed."
- Display name: "A stratified subset can estimate a full benchmark's rate" (slug kept; current "Stratify a cheap benchmark subset by each item's past outcomes").
- Path: direct statement edit with History at the evaluation theme closeout.

## surrogate-scores-cut-eval-labels (pattern; no direct record)
- Conflict: its statement says the corrected interval stays valid; evaluation/6 and the preread make that conditional on credible labels, sampling weights, sample size and the method's assumptions.
- Current (40 words): "Applied to evals where true labels are costly: score every item with a cheap surrogate, such as a judge, and correct its bias with true labels on a random subset. The interval stays valid and narrows as the surrogate improves."
- Draft (38 words): "Applied to evals where true labels are costly: a cheap surrogate, such as a judge, corrected with credible labels on a suitable sample, can save labels. Savings and interval validity depend on the correction and the method's assumptions."
- Display name: "A corrected cheap surrogate can cut the labels an eval needs" (slug kept; current "A corrected cheap surrogate cuts the labels an eval needs").
- Path: direct statement edit with History at the evaluation theme closeout.

## zero-count-bounds-the-rate (technique; read)
- Conflict: its statement gives a numeric bound to report beside every zero; evaluation/6 keeps zero failures from implying zero risk, uses methods fitting the sample size, dependence and stopping, and reports uncertainty where the claim needs it. The source formula stays historical technique detail in its annotations.
- Current (28 words): "No events in n independent trials does not mean no risk, since the 95% upper bound on the rate is about 3/n. Report that bound beside every zero."
- Draft (33 words): "No observed events does not prove no risk. Where the claim needs a bound, choose a method suited to the sample size, dependence and stopping procedure, state its assumptions and distinguish untested cases."
- Display name: "Zero observed events do not prove no risk" (slug kept; current "Zero events in n trials bounds the rate, it does not erase it").
- Path: direct statement edit with History at the evaluation theme closeout; its READ record (2026-11-16T21:07:06.020Z) and override preserved exactly, with no proposal or invented agreement.

## significant-and-meaningful-win (technique; no direct record)
- Conflict: its statement treats an upper bound above a chosen gamma as a meaningful win, with one bootstrap test; evaluation/6 says significance alone is not usefulness and requires no universal formula or margin.
- Current (36 words): "Decide A beats B on P(A > B), the share of paired runs A wins: require the bootstrap interval's lower bound above 0.5 (significant) and its upper bound above a chosen gamma such as 0.75 (meaningful)."
- Draft (40 words): "One option decides A beats B on the share of paired runs A wins, with a justified interval and margin. A lower bound above 0.5 suggests a win; an upper bound above a gamma does not establish a meaningful effect."
- Display name: "Read a paired win share against a justified margin" (slug kept; current "Call a win only when it is significant and meaningful").
- Path: direct statement edit with History at the evaluation theme closeout.

## verdict-from-p-mde-as-design (technique; no direct record)
- Conflict: its statement labels a gap from its p-value alone on a fixed 0.005 ladder; evaluation/6 requires methods fitting the question, says significance alone is not usefulness, and requires no universal threshold.
- Current (37 words): "Label a claimed gap from its p-value alone: clear below 0.005, marginal below alpha, otherwise not distinguishable. Report the minimum detectable effect as a property of the design, never as an underpowered verdict on the observed result."
- Draft (37 words): "Describe a claimed gap with its estimate and uncertainty, not a p-value alone or a fixed threshold ladder. Report the minimum detectable effect as a property of the design, not as a verdict on the observed result."
- Display name: "Report a gap's estimate and uncertainty; the detectable effect describes the design" (slug kept; current "Verdicts from the p-value; the detectable effect describes the design").
- Path: direct statement edit with History at the evaluation theme closeout.

## underpowered-is-no-verdict (technique; no direct record)
- Conflict: its statement requires the minimum detectable effect beside every promote or reject call; evaluation/6 uses design sensitivity where useful, records inconclusive results, and does not veto an observed result by retrospective power alone.
- Current (22 words): "Report the minimum detectable effect beside every promote or reject call, and make "underpowered, no verdict" a third outcome separate from "rejected"."
- Draft (28 words): "Where design sensitivity matters, report the minimum detectable effect, and keep an inconclusive result apart from a rejection. Do not veto an observed result by retrospective power alone."
- Display name: "Report an inconclusive result apart from a rejection" (slug kept; current "Report "underpowered, no verdict" apart from "rejected"").
- Path: direct statement edit with History at the evaluation theme closeout.

## drop-flaky-items-from-selection-split (technique; no direct record)
- Conflict: its statement down-weights or sets aside the flakiest items from the selection split; evaluation/6 keeps important rare and difficult cases rather than removing them to clean rankings.
- Current (29 words): "Measure each item's flip rate across repeat runs of one fixed candidate, and down-weight or set aside the flakiest items from the selection split, leaving the audit split untouched."
- Draft (38 words): "Measure each item's flip rate across repeat runs of one fixed candidate. Flakiness can inform how a selection split is weighted, but important real variability is not set aside merely to clean rankings; the audit split stays untouched."
- Display name: "Measure item flakiness without discarding important variability" (slug kept; current "Set aside items that flip across repeats of one fixed candidate").
- Path: direct statement edit with History at the evaluation theme closeout.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| small-gaps-need-intervals | principle | signed 2026-11-18T14:49:29.404Z | 40 | 33 | Report claim-appropriate spread before ranking |
| small-n-needs-exact-intervals | principle | signed 2026-11-16T21:08:25.973Z | 34 | 40 | Small evals need intervals that fit the data, with assumptions stated |
| report-repeat-success | principle | signed 2026-11-16T21:07:25.658Z | 31 | 34 | Report repeat success where consistency matters |
| judge-eval-by-signal-to-noise | principle | read | 37 | 35 | Judge an eval's power to distinguish options by spread against rerun noise |
| report-the-tail-beside-the-median | principle | no direct record | 36 | 29 | Report the slow tail where it matters |
| subset-stratified-by-past-outcome | process | no direct record | 39 | 40 | A stratified subset can estimate a full benchmark's rate |
| surrogate-scores-cut-eval-labels | pattern | no direct record | 40 | 38 | A corrected cheap surrogate can cut the labels an eval needs |
| zero-count-bounds-the-rate | technique | read | 28 | 33 | Zero observed events do not prove no risk |
| significant-and-meaningful-win | technique | no direct record | 36 | 40 | Read a paired win share against a justified margin |
| verdict-from-p-mde-as-design | technique | no direct record | 37 | 37 | Report a gap's estimate and uncertainty; the detectable effect describes the design |
| underpowered-is-no-verdict | technique | no direct record | 22 | 28 | Report an inconclusive result apart from a rejection |
| drop-flaky-items-from-selection-split | technique | no direct record | 29 | 38 | Measure item flakiness without discarding important variability |

## Scope and reconciliation
- Scope: evaluation/6's bundle holds 350 items; the reviewer's preread targeted 68 (all 9 ideas, 35 findings and 24 techniques). This inventory read all 9 idea statements, their frontmatter, relations and every incoming relation with reason text; the other 341 items were not read for it, except five preread technique annotations drafted here as direct contradictions (zero-count-bounds-the-rate, significant-and-meaningful-win, verdict-from-p-mde-as-design, underpowered-is-no-verdict, drop-flaky-items-from-selection-split); their source notes remain historical evidence. zero-count-bounds-the-rate's concepts/ file is dropped (demoted to the live evidence/ technique) and is not edited; the draft is for the live evidence/ technique, whose READ record (2026-11-16T21:07:06.020Z), already text-mismatched, is preserved unchanged.
- Direct records: small-gaps-need-intervals, small-n-needs-exact-intervals, report-repeat-success and many-comparisons-inflate-the-best are signed; judge-eval-by-signal-to-noise and zero-count-bounds-the-rate keep their READ records exactly, their drafts and metadata being direct edits with History, with no proposal or invented agreement.
- Not drafted (compatible): many-comparisons-inflate-the-best (signed; it names the selection problem, and evaluation/6 adds the remedy) and stop-repeats-on-the-decision (stopping on what the result is used for is consistent).
- Overlap with earlier queues: no slug and field here appears in the evaluation/1 to /5 drafts or metadata, which are unchanged; evaluation/4 queues plan-benchmark-retirement's relation to judge-eval-by-signal-to-noise, a field of a different idea.
- Title rename: evaluation/2 to /5 and the pending improving-the-harness/1 each had one citation of the old evaluation/6 title, updated to the new text with a History line; their policies are unchanged.

## Bundle impacts (agreed decision records whose bundle holds a changed item)
- none

## JSON (drafts)
```json
[
 {
  "slug": "small-gaps-need-intervals",
  "draft": "Where a ranking or claim needs it, report uncertainty suited to the claim, from repeats or intervals over the relevant units. Small gaps can be noise, especially when systems disagree on many items.",
  "display_name": "Report claim-appropriate spread before ranking"
 },
 {
  "slug": "small-n-needs-exact-intervals",
  "draft": "Applied to small evals of binary outcomes: mean plus or minus 1.96 standard errors can be too narrow, especially at zero or full success. Choose a method fitting the metric, dependence and stopping, such as Wilson or Beta-posterior, stating assumptions.",
  "display_name": "Small evals need intervals that fit the data, with assumptions stated"
 },
 {
  "slug": "report-repeat-success",
  "draft": "A mean success rate hides whether an agent solves the same task every time. Where consistent performance matters, report per-task variation or repeated success with retry costs, stating trial counts, shared state and dependence.",
  "display_name": "Report repeat success where consistency matters"
 },
 {
  "slug": "judge-eval-by-signal-to-noise",
  "draft": "Applied to choosing an eval to distinguish options: assess relevant differences against measurement variation. Improve useful signal without discarding important cases or changing the outcome measured; all-pass regression or safety checks can serve their purpose.",
  "display_name": "Judge an eval's power to distinguish options by spread against rerun noise"
 },
 {
  "slug": "report-the-tail-beside-the-median",
  "draft": "When durations or costs are skewed and slow cases matter to users or budgets, choose summaries and distribution details for that use, including consequential slow cases and unfinished work.",
  "display_name": "Report the slow tail where it matters"
 },
 {
  "slug": "subset-stratified-by-past-outcome",
  "draft": "To estimate a full benchmark's rate from a small subset across reruns, stratifying items by past pass count is one option. Check its accuracy for the intended use; it can support rate decisions, never claims that every required case passed.",
  "display_name": "A stratified subset can estimate a full benchmark's rate"
 },
 {
  "slug": "surrogate-scores-cut-eval-labels",
  "draft": "Applied to evals where true labels are costly: a cheap surrogate, such as a judge, corrected with credible labels on a suitable sample, can save labels. Savings and interval validity depend on the correction and the method's assumptions.",
  "display_name": "A corrected cheap surrogate can cut the labels an eval needs"
 },
 {
  "slug": "zero-count-bounds-the-rate",
  "draft": "No observed events does not prove no risk. Where the claim needs a bound, choose a method suited to the sample size, dependence and stopping procedure, state its assumptions and distinguish untested cases.",
  "display_name": "Zero observed events do not prove no risk"
 },
 {
  "slug": "significant-and-meaningful-win",
  "draft": "One option decides A beats B on the share of paired runs A wins, with a justified interval and margin. A lower bound above 0.5 suggests a win; an upper bound above a gamma does not establish a meaningful effect.",
  "display_name": "Read a paired win share against a justified margin"
 },
 {
  "slug": "verdict-from-p-mde-as-design",
  "draft": "Describe a claimed gap with its estimate and uncertainty, not a p-value alone or a fixed threshold ladder. Report the minimum detectable effect as a property of the design, not as a verdict on the observed result.",
  "display_name": "Report a gap's estimate and uncertainty; the detectable effect describes the design"
 },
 {
  "slug": "underpowered-is-no-verdict",
  "draft": "Where design sensitivity matters, report the minimum detectable effect, and keep an inconclusive result apart from a rejection. Do not veto an observed result by retrospective power alone.",
  "display_name": "Report an inconclusive result apart from a rejection"
 },
 {
  "slug": "drop-flaky-items-from-selection-split",
  "draft": "Measure each item's flip rate across repeat runs of one fixed candidate. Flakiness can inform how a selection split is weighted, but important real variability is not set aside merely to clean rankings; the audit split stays untouched.",
  "display_name": "Measure item flakiness without discarding important variability"
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at e5b59540; review/codex-review/evaluation-6-audit-2026-11-27.md)
- Accepted as unapplied candidates: the twelve drafts above (33, 40, 34, 35, 29, 40, 38, 33, 40, 37, 28 and 38 words as listed), with their display names, and the two typed metadata entries in review/evaluation-6-metadata-2026-11-27.json.
- Signed (3; ./sb propose, owner acceptance under the standing recording authorization, export, pull at the closeout; signatures intact until then): small-gaps-need-intervals, small-n-needs-exact-intervals, report-repeat-success.
- READ-recorded (2; direct edits with History; READ records and overrides preserved exactly, with no proposal or invented agreement): judge-eval-by-signal-to-noise, zero-count-bounds-the-rate. zero-count-bounds-the-rate targets the live evidence/ technique; its dropped concepts/ file stays untouched.
- Direct edits with History (7): report-the-tail-beside-the-median, subset-stratified-by-past-outcome, surrogate-scores-cut-eval-labels, significant-and-meaningful-win, verdict-from-p-mde-as-design, underpowered-is-no-verdict, drop-flaky-items-from-selection-split.
- No bundle refresh from evaluation/6; the cumulative evaluation queue is 74 drafts, 49 unique metadata fields and one bundle refresh (decision:context-engineering/4).
