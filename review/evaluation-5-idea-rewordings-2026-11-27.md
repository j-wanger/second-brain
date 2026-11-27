# evaluation/5: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md (owner answer "Yes"). Signed ideas go through ./sb propose and owner acceptance at the evaluation theme closeout; unsigned ones are direct statement edits with History then. Signed records, all 50 live decision bundles and the agreement cache are unchanged now. Metadata fields are in review/evaluation-5-metadata-2026-11-27.json only (not repeated here).

## check-the-scoring-instrument (principle; signed 2026-11-16T12:51:23.733Z)
- Conflict: its statement requires invariants, including a replay that reproduces recorded results, before trusting scores; evaluation/5 exercises the relevant measurement paths with correct, incorrect and missing cases, reuses reliable checks and requires no every-invariant run or full replay at every scoring.
- Current (39 words): "The code that grades, logs, replays and costs a run can fail silently yet print a plausible number. Check it with invariants before trusting scores: the graded fraction, a replay that reproduces recorded results, and who wrote each record."
- Draft (37 words): "The code that grades, logs, replays and costs a run can fail silently yet print a plausible number. Exercise the relevant paths with correct, incorrect and missing-result cases, reusing reliable checks and reassessing them after invalidating changes."
- Display name: "Check that the scoring code actually measures" (slug kept; current "The scoring code is part of the measurement; check it").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## label-independent-of-compared-systems (principle; signed 2026-11-17T00:17:00.910Z)
- Conflict: its statement requires labels independent of any compared system; evaluation/5 lets people, tools and models, compared systems included, suggest candidates, provided none validates itself, checks producer bias and credits valid answers missing from the reference.
- Current (35 words): "Labels drawn from one compared system's output can favour that system: what only the others find goes unlabelled and scores as wrong. Label the items a task actually needed, independent of any system being compared."
- Draft (36 words): "Labels drawn from one compared system's output can favour it: what only the others find scores as wrong. Compared systems may suggest candidates, but check labels against task evidence and credit valid answers the reference lacks."
- Display name: "Check labels against task evidence, not the compared systems" (slug kept; current "Draw ground-truth labels independent of the systems compared").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## planted-ground-truth (pattern; signed 2026-11-16T05:58:10.040Z)
- Conflict: its statement presents planting as the way to score exactly; evaluation/5 makes planted items optional probes, verified to create the intended condition and to be detectable, and does not take a location or identifier match as understanding.
- Current (26 words): "Hide known items with labelled locations inside realistic filler, so both whether they were found and whether the final answer is right can be scored exactly."
- Draft (35 words): "Optionally hide known items with labelled locations in realistic filler to score finding and the final answer. Verify each plant creates the intended condition and is detectable; a location match alone does not show understanding."
- Display name: "Plant known items as verified probes" (slug kept; current "Plant known items to score exactly").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## preregister-runs-keep-failures (process; signed 2026-11-16T05:57:04.172Z)
- Conflict: its statement requires writing down every run before it starts; evaluation/5 fixes the plan before results only for a planned comparison or acceptance claim, allows a documented adaptive plan and labelled exploratory or retrospective work, and keeps every attempt visible.
- Current (32 words): "Write down every run before it starts and keep each outcome, including skips, timeouts and infrastructure failures, then audit the wins for shortcuts. A score from runs chosen afterwards cannot be trusted."
- Draft (34 words): "For a planned comparison or acceptance claim, fix cases, measures, failure treatment, exclusions and stopping rules before inspecting results. Keep every attempt visible, failed, skipped and retried included, and label exploratory analysis as such."
- Display name: "Plan confirmatory comparisons before results and keep every attempt" (slug kept; current "Record every attempt before it runs, failures included").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## record-harness-version (principle; signed 2026-11-16T21:22:05.322Z)
- Conflict: its statement allows comparisons only within one version; evaluation/5 treats comparing different models or harness versions as legitimate when other relevant conditions are held comparable or the conclusion qualified, and records requested and observed settings.
- Current (37 words): "A change in an agent's quality or cost can come from its harness (prompt, tools, context handling, loop) with the model unchanged. Record harness and model version with every result, and compare results only within one version."
- Draft (37 words): "A change in an agent's quality or cost can come from its harness with the model unchanged. Record the effective model, harness and settings with each result; compare versions with other conditions comparable or the conclusion qualified."
- Display name: "Record the effective harness and model with every result" (slug kept; current "Record the harness version with every result").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## compare-within-one-judge (principle; no direct record)
- Conflict: its statement bars comparing levels across judges and requires a second-judge rescore of a headline gain; evaluation/5 uses common scoring, established comparability or separate results, and uses a second judge only where it resolves meaningful uncertainty, agreement not being proof.
- Current (36 words): "Model judges agree more on which condition is better than on score levels. Compare conditions under one fixed judge, never levels across judges, and re-score a headline gain under a second judge before trusting its size."
- Draft (34 words): "Model judges agree more on which condition is better than on score levels. Compare conditions under common scoring or established comparability; a second judge can help with meaningful uncertainty, but agreement is not proof."
- Display name: "Compare conditions under common or reconciled scoring" (slug kept; current "Compare conditions within one judge, not score levels across judges").
- Path: direct statement edit with History at the evaluation theme closeout.

## measure-labeller-agreement (principle; no direct record)
- Conflict: its statement has more than one person label an overlapping sample for any human ground truth; evaluation/5 uses suitable independent checks for consequential or ambiguous judgments, resolves disagreements, and requires no panel for obvious answers.
- Current (31 words): "Human labels used as ground truth can be noisy: have more than one person label an overlapping sample independently, report their agreement, and read any judge's agreement with people against it."
- Draft (30 words): "Human labels used as ground truth can be noisy. For consequential or ambiguous labels, have people label an overlapping sample independently and resolve disagreements; agreement alone does not prove correctness."
- Display name: "Check consequential or ambiguous human labels independently" (slug kept; current "Measure how far the human labellers agree").
- Path: direct statement edit with History at the evaluation theme closeout.

## pin-live-answers-in-time (principle; no direct record)
- Conflict: its statement requires pinning by cutoff, snapshot or immutable ID; evaluation/5 establishes the relevant time and keeps enough evidence to check the answer, so a current-world task does not fail a correct newer answer.
- Current (37 words): "When a task's answer comes from a live source, pin it with a cutoff date, a bundled snapshot or immutable IDs. Otherwise the gold answer drifts and the checker fails an agent that correctly finds newer information."
- Draft (37 words): "When a task's answer comes from a live source, establish the relevant time and keep evidence to check it, such as a cutoff, snapshot or stable ID. A current-world task must not fail a correct newer answer."
- Display name: unchanged ("Pin a task's gold answer to a date when it comes from a live source").
- Path: direct statement edit with History at the evaluation theme closeout.

## separate-environment-faults (principle; no direct record)
- Conflict: its statement labels each failure as environment or agent fault; evaluation/5 allows infrastructure, agent, both or unknown causes, separates outcome from cause, and still counts environment problems a product is expected to handle.
- Current (36 words): "Before counting a failure against the agent, check that its environment could run the task. Label each failure as environment or agent fault and report environment faults apart; a broken setup otherwise scores as agent failure."
- Draft (34 words): "Before counting a failure against the agent, check whether its environment could run the task. Attribute it to infrastructure, agent, both or unknown, and still count environment problems the product is expected to handle."
- Display name: "Separate environment causes from agent failures without erasing them" (slug kept; current "Count environment faults apart from agent failures").
- Path: direct statement edit with History at the evaluation theme closeout.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| check-the-scoring-instrument | principle | signed 2026-11-16T12:51:23.733Z | 39 | 37 | Check that the scoring code actually measures |
| label-independent-of-compared-systems | principle | signed 2026-11-17T00:17:00.910Z | 35 | 36 | Check labels against task evidence, not the compared systems |
| planted-ground-truth | pattern | signed 2026-11-16T05:58:10.040Z | 26 | 35 | Plant known items as verified probes |
| preregister-runs-keep-failures | process | signed 2026-11-16T05:57:04.172Z | 32 | 34 | Plan confirmatory comparisons before results and keep every attempt |
| record-harness-version | principle | signed 2026-11-16T21:22:05.322Z | 37 | 37 | Record the effective harness and model with every result |
| compare-within-one-judge | principle | no direct record | 36 | 34 | Compare conditions under common or reconciled scoring |
| measure-labeller-agreement | principle | no direct record | 31 | 30 | Check consequential or ambiguous human labels independently |
| pin-live-answers-in-time | principle | no direct record | 37 | 37 | unchanged |
| separate-environment-faults | principle | no direct record | 36 | 34 | Separate environment causes from agent failures without erasing them |

## Scope and reconciliation
- Scope: evaluation/5's bundle holds 634 items; the reviewer's preread targeted 73 (all 9 ideas, 42 findings and 22 techniques). This inventory read all 9 idea statements, their frontmatter, relations and every incoming relation with reason text; the other 625 items were not read for it.
- Duplicate relation: label-independent-of-compared-systems has two relations to check-the-scoring-instrument, one supports and one overlaps; each queued field names its type, and each before value is that relation's own reason. The overlaps reason matches the text of own-benchmark-errors-flatter's relation and reads as misplaced; the draft gives it its own meaning.
- Overlap with earlier queues: no slug and field here appears in the evaluation/1 to /4 drafts or metadata, which are unchanged.
- Title rename: evaluation/3, evaluation/4 and the pending evaluation/7 each had one citation of the old evaluation/5 title, updated to the new text with a History line; their policies are unchanged.

## Bundle impacts (agreed decision records whose bundle holds a changed item)
- none

## JSON (drafts)
```json
[
 {
  "slug": "check-the-scoring-instrument",
  "draft": "The code that grades, logs, replays and costs a run can fail silently yet print a plausible number. Exercise the relevant paths with correct, incorrect and missing-result cases, reusing reliable checks and reassessing them after invalidating changes.",
  "display_name": "Check that the scoring code actually measures"
 },
 {
  "slug": "label-independent-of-compared-systems",
  "draft": "Labels drawn from one compared system's output can favour it: what only the others find scores as wrong. Compared systems may suggest candidates, but check labels against task evidence and credit valid answers the reference lacks.",
  "display_name": "Check labels against task evidence, not the compared systems"
 },
 {
  "slug": "planted-ground-truth",
  "draft": "Optionally hide known items with labelled locations in realistic filler to score finding and the final answer. Verify each plant creates the intended condition and is detectable; a location match alone does not show understanding.",
  "display_name": "Plant known items as verified probes"
 },
 {
  "slug": "preregister-runs-keep-failures",
  "draft": "For a planned comparison or acceptance claim, fix cases, measures, failure treatment, exclusions and stopping rules before inspecting results. Keep every attempt visible, failed, skipped and retried included, and label exploratory analysis as such.",
  "display_name": "Plan confirmatory comparisons before results and keep every attempt"
 },
 {
  "slug": "record-harness-version",
  "draft": "A change in an agent's quality or cost can come from its harness with the model unchanged. Record the effective model, harness and settings with each result; compare versions with other conditions comparable or the conclusion qualified.",
  "display_name": "Record the effective harness and model with every result"
 },
 {
  "slug": "compare-within-one-judge",
  "draft": "Model judges agree more on which condition is better than on score levels. Compare conditions under common scoring or established comparability; a second judge can help with meaningful uncertainty, but agreement is not proof.",
  "display_name": "Compare conditions under common or reconciled scoring"
 },
 {
  "slug": "measure-labeller-agreement",
  "draft": "Human labels used as ground truth can be noisy. For consequential or ambiguous labels, have people label an overlapping sample independently and resolve disagreements; agreement alone does not prove correctness.",
  "display_name": "Check consequential or ambiguous human labels independently"
 },
 {
  "slug": "pin-live-answers-in-time",
  "draft": "When a task's answer comes from a live source, establish the relevant time and keep evidence to check it, such as a cutoff, snapshot or stable ID. A current-world task must not fail a correct newer answer.",
  "display_name": null
 },
 {
  "slug": "separate-environment-faults",
  "draft": "Before counting a failure against the agent, check whether its environment could run the task. Attribute it to infrastructure, agent, both or unknown, and still count environment problems the product is expected to handle.",
  "display_name": "Separate environment causes from agent failures without erasing them"
 }
]
```
