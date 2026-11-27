# evaluation/6: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md (owner answer "Agreed"). Signed ideas go through ./sb propose and owner acceptance at the evaluation theme closeout; unsigned ones are direct statement edits with History then. Signed records, all 50 live decision bundles and the agreement cache are unchanged now. Metadata fields are in review/evaluation-6-metadata-2026-11-27.json only (not repeated here).

## small-gaps-need-intervals (principle; signed 2026-11-18T14:49:29.404Z)
- Conflict: its statement requires spread with each score; evaluation/6 reports uncertainty where the claim needs it, not on every number, and allows an exact check of a fixed artifact or a labelled exploratory result without an interval.
- Current (40 words): "Run repeats or compute intervals and report the spread with each score. On a few hundred items, gaps of a few points are often noise unless the systems agree on nearly all items, and a ranking without spread cannot tell."
- Draft (35 words): "Where a ranking or claim needs it, report the spread from repeats or intervals. On a few hundred items, gaps of a few points are often noise unless the systems agree on nearly all items."
- Display name: unchanged ("Report run-to-run spread before ranking").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## small-n-needs-exact-intervals (principle; signed 2026-11-16T21:08:25.973Z)
- Conflict: its statement prescribes Wilson or Beta-posterior intervals; evaluation/6 requires a method fitting the metric, sample size and procedure, with assumptions disclosed and no automatic preference for a named method.
- Current (34 words): "Applied to evals of fewer than a few hundred items: mean plus or minus 1.96 standard errors is too narrow and collapses at 0 or N successes. Use a Wilson or Beta-posterior interval instead."
- Draft (40 words): "Applied to evals of fewer than a few hundred items: mean plus or minus 1.96 standard errors is too narrow and collapses at 0 or N successes. Use a method that holds at small N, such as Wilson or Beta-posterior."
- Display name: "Small evals need intervals that hold at small N, with assumptions stated" (slug kept; current "Small evals need intervals that hold at small N").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## report-repeat-success (principle; signed 2026-11-16T21:07:25.658Z)
- Conflict: its statement requires running each task several times and reporting the chance all k tries succeed; evaluation/6 examines consistency where reliable repeat performance matters, distinguishes retries from consistency with costs included, and requires no all-runs score everywhere.
- Current (31 words): "A mean success rate hides whether an agent solves the same task every time. Run each task several times and report the chance that all k tries succeed beside the mean."
- Draft (32 words): "A mean success rate hides whether an agent solves the same task every time. Where consistent repeat performance matters, report repeated success, retries and their costs, stating k, resets and shared state."
- Display name: "Report repeat success where consistency matters" (slug kept; current "Report whether an agent solves the same task every time").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## judge-eval-by-signal-to-noise (principle; read)
- Conflict: its statement raises the ratio by dropping noisy items; evaluation/6 keeps important rare and difficult cases rather than removing them to clean rankings, and the preread bounds its source to pretraining checkpoints.
- Current (37 words): "Applied to choosing an eval: whether it can rank options depends on the spread between compared systems divided by one system's rerun noise. Neither alone predicts it; raise the ratio by dropping noisy items or scoring continuously."
- Draft (37 words): "Applied to choosing an eval: whether it can rank options depends on the spread between compared systems divided by one system's rerun noise. Raise the ratio by reducing noise or scoring validly, not by dropping important cases."
- Display name: unchanged ("An eval decides only if spread between systems beats rerun noise").
- Path: direct statement edit with History at the evaluation theme closeout; its READ record (2026-11-16T21:01:53.375Z) and override preserved exactly, with no proposal or invented agreement.

## report-the-tail-beside-the-median (principle; no direct record)
- Conflict: its statement requires a tail percentile and tail share beside the median and says the tail is what people complain about; evaluation/6 shows the distribution details relevant to users and budgets, requires no particular percentile everywhere, and keeps unfinished work visible.
- Current (36 words): "When durations or costs are skewed, report a tail percentile and the tail's share of the total beside the median. A median-only target hides where most time goes, and the tail is what people complain about."
- Draft (30 words): "When durations or costs are skewed and the slow cases matter to users or budgets, show the relevant distribution details beside the median, including consequential slow cases and unfinished work."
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
- Draft (40 words): "Applied to evals where true labels are costly: score items with a cheap surrogate, such as a judge, and correct its bias with credible labels on a suitable sample. Under its assumptions, the interval stays valid as the surrogate improves."
- Display name: unchanged ("A corrected cheap surrogate cuts the labels an eval needs").
- Path: direct statement edit with History at the evaluation theme closeout.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| small-gaps-need-intervals | principle | signed 2026-11-18T14:49:29.404Z | 40 | 35 | unchanged |
| small-n-needs-exact-intervals | principle | signed 2026-11-16T21:08:25.973Z | 34 | 40 | Small evals need intervals that hold at small N, with assumptions stated |
| report-repeat-success | principle | signed 2026-11-16T21:07:25.658Z | 31 | 32 | Report repeat success where consistency matters |
| judge-eval-by-signal-to-noise | principle | read | 37 | 37 | unchanged |
| report-the-tail-beside-the-median | principle | no direct record | 36 | 30 | Report the slow tail where it matters |
| subset-stratified-by-past-outcome | process | no direct record | 39 | 40 | A stratified subset can estimate a full benchmark's rate |
| surrogate-scores-cut-eval-labels | pattern | no direct record | 40 | 40 | unchanged |

## Scope and reconciliation
- Scope: evaluation/6's bundle holds 350 items; the reviewer's preread targeted 68 (all 9 ideas, 35 findings and 24 techniques). This inventory read all 9 idea statements, their frontmatter, relations and every incoming relation with reason text; the other 341 items were not read for it.
- Direct records: small-gaps-need-intervals, small-n-needs-exact-intervals, report-repeat-success and many-comparisons-inflate-the-best are signed; judge-eval-by-signal-to-noise keeps its READ record exactly, its draft and metadata being direct edits with History, with no proposal or invented agreement.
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
  "draft": "Where a ranking or claim needs it, report the spread from repeats or intervals. On a few hundred items, gaps of a few points are often noise unless the systems agree on nearly all items.",
  "display_name": null
 },
 {
  "slug": "small-n-needs-exact-intervals",
  "draft": "Applied to evals of fewer than a few hundred items: mean plus or minus 1.96 standard errors is too narrow and collapses at 0 or N successes. Use a method that holds at small N, such as Wilson or Beta-posterior.",
  "display_name": "Small evals need intervals that hold at small N, with assumptions stated"
 },
 {
  "slug": "report-repeat-success",
  "draft": "A mean success rate hides whether an agent solves the same task every time. Where consistent repeat performance matters, report repeated success, retries and their costs, stating k, resets and shared state.",
  "display_name": "Report repeat success where consistency matters"
 },
 {
  "slug": "judge-eval-by-signal-to-noise",
  "draft": "Applied to choosing an eval: whether it can rank options depends on the spread between compared systems divided by one system's rerun noise. Raise the ratio by reducing noise or scoring validly, not by dropping important cases.",
  "display_name": null
 },
 {
  "slug": "report-the-tail-beside-the-median",
  "draft": "When durations or costs are skewed and the slow cases matter to users or budgets, show the relevant distribution details beside the median, including consequential slow cases and unfinished work.",
  "display_name": "Report the slow tail where it matters"
 },
 {
  "slug": "subset-stratified-by-past-outcome",
  "draft": "To estimate a full benchmark's rate from a small subset across reruns, stratifying items by past pass count is one option. Check its accuracy for the intended use; it can support rate decisions, never claims that every required case passed.",
  "display_name": "A stratified subset can estimate a full benchmark's rate"
 },
 {
  "slug": "surrogate-scores-cut-eval-labels",
  "draft": "Applied to evals where true labels are costly: score items with a cheap surrogate, such as a judge, and correct its bias with credible labels on a suitable sample. Under its assumptions, the interval stays valid as the surrogate improves.",
  "display_name": null
 }
]
```
