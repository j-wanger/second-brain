# evaluation/3: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md (owner answer "Yes"). Signed ideas go through ./sb propose and owner acceptance at the evaluation theme closeout; unsigned ones are direct statement edits with History then. Signed records, all 50 live decision bundles and the agreement cache are unchanged now. Metadata fields are in review/evaluation-3-metadata-2026-11-27.json only (not repeated here).

## obligations-before-prohibitions (principle; signed 2026-11-16T05:57:35.143Z)
- Conflict: its statement makes what a system must do the headline and prohibitions a guard; evaluation/3 measures what the system must accomplish and what it must preserve or avoid, keeps safety and permission requirements binding, lets a safety evaluation focus on prevention, and counts a warranted refusal or no action as success.
- Current (32 words): "Score what a system must do as the headline, and what it must not do as a guard. A system that does nothing, or a test that asserts nothing, passes every prohibition."
- Draft (38 words): "Measure what a system must accomplish and what it must preserve or avoid; safety and permission requirements stay binding. Empty work earns no credit where useful work was required, though a warranted refusal or no action can succeed."
- Display name: "Doing nothing must not pass when useful work was required" (slug kept; current "Doing nothing passes every prohibition").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## no-weighted-composite-score (principle; signed 2026-11-16T05:57:30.634Z)
- Conflict: its statement bans one combined score; evaluation/3 reports groups, requirements and dimensions separately where a total would hide a weakness, and allows an overall or weighted score whose purpose, components and weights are justified and visible, with important failures retained and no mandatory requirement traded away.
- Current (29 words): "Report a result per question or task class, not as one combined score. Weights are knobs, and an average hides a change that helps one class and hurts another."
- Draft (38 words): "Report results by relevant group or requirement where a total would hide a weakness or trade-off. A weighted score can help if its purpose, components and weights are justified and visible and no mandatory requirement is traded away."
- Display name: "Show the parts a combined score would hide" (slug kept; current "Score per class, not one combined number").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## open-output-over-multiple-choice (principle; signed 2026-11-16T05:57:39.820Z)
- Conflict: its statement rules out scoring picks among offered options; evaluation/3 allows multiple-choice or constrained tasks when the real decision has that form or as clearly scoped diagnostics, while hinted or isolated-step success cannot stand in for an open-ended or broader workflow claim.
- Current (31 words): "Score the agent on the kind of output it gives in real use, not on picking among offered options. Choices hint at the answer and hide failures that open output exposes."
- Draft (36 words): "Score the agent on the kind of output it gives in real use. Offered options can hint at the answer, so they suit real discrete decisions or scoped diagnostics, not claims about open-ended or broader work."
- Display name: "Score the output form real use has" (slug kept; current "Multiple choice hides failures that open answers show").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## score-final-state (principle; signed 2026-11-16T05:57:25.874Z)
- Conflict: its statement judges only what holds at the end; evaluation/3 checks the final deliverable and also retains relevant intermediate obligations, regressions and harmful actions, which a later repair does not erase, while ordinary internal revision is not automatically a failure.
- Current (27 words): "In a multi-turn run, judge what holds at the end. Crediting a check that passed in any turn rewards work that was right once and later broken."
- Draft (39 words): "In a multi-turn run, judge what holds in the delivered result; an earlier pass does not show it works. Keep relevant intermediate obligations, regressions and harmful actions, which a later repair does not erase; ordinary revision is not failure."
- Display name: "Score the delivered state and keep intermediate harms" (slug kept; current "Score the final state, not the best turn").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## score-decisions-as-made (principle; signed 2026-11-16T05:57:19.383Z)
- Conflict: its statement requires measuring effect by re-running and treats simulated outcomes as overstating; evaluation/3 judges each decision on the information available then, lets later evidence establish what happened without presenting it as known, and allows simulations and hypothetical outcomes labelled with their assumptions.
- Current (39 words): "When a system decides as a stream goes by, grade each decision as it stood at that moment, and measure its effect by re-running with it in place. Labels revised later and outcomes simulated after the fact overstate it."
- Draft (37 words): "When a system decides as a stream goes by, grade each decision on the information available then, apart from the outcome learned later. Later evidence must not pass as known then; label simulated outcomes with their assumptions."
- Display name: unchanged ("Score an online decision on what it knew then").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## count-feedback-rounds (principle; signed 2026-11-16T05:57:47.525Z)
- Conflict: its statement makes counting correction rounds a standing score; evaluation/3 chooses diagnostics for the decisions they inform, preserves failed and unfinished work when reporting effort, and says fewer rounds alone do not prove improvement.
- Current (27 words): "Score how many correction rounds an agent needs before it succeeds (first try, within two), not only whether it ends correct. A final pass hides costly back-and-forth."
- Draft (36 words): "Where effort matters, count the correction rounds an agent needs, keeping failed and unfinished attempts, not only whether it ends correct. A final pass hides costly back-and-forth, but fewer rounds alone do not prove better work."
- Display name: "Count feedback rounds where effort matters" (slug kept; current "Count the feedback rounds an agent needs").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## passing-code-still-erodes (principle; signed 2026-11-16T20:54:55.600Z)
- Conflict: its statement requires a deterministic structure measure beside the pass rate; evaluation/3 treats code shape as a proxy to validate with its limits visible, requires no fixed code-quality formula, and evaluates maintainability as a requirement when it is part of the intended result.
- Current (29 words): "Agent code can pass its tests while growing verbose and tangled across iterations, so a pass rate hides it. Track structure with a deterministic measure beside the pass rate."
- Draft (34 words): "Agent code can pass its tests while growing verbose and tangled, so a pass rate can hide it. Where maintainability matters, assess it suitably; structure measures are optional proxies, validated and with limits visible."
- Display name: unchanged ("Passing code can still erode").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## trivial-baseline-beside-skewed-scores (principle; signed 2026-11-16T21:07:49.858Z)
- Conflict: its statement requires the trivial answer's score beside every rate; evaluation/3 uses suitable simple baselines where they help interpret a score and shows consequential misses and false alarms when a common class could dominate.
- Current (29 words): "When one label dominates the data, a classifier can score high accuracy or F1 by always giving that label. Print the score of that trivial answer beside every rate."
- Draft (31 words): "When one label dominates, a classifier can score high accuracy or F1 by always giving it. Show a suitable trivial baseline and the consequential misses and false alarms beside such rates."
- Display name: "Show a trivial baseline and the misses beside skewed scores" (slug kept; current "Show the trivial baseline beside a score on skewed data").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## evaluate-memory-over-time (principle; signed 2026-11-16T05:58:20.412Z)
- Conflict: its statement says memory must be scored at several points, not in one snapshot, and that a single scored run cannot show several failures; evaluation/3 tests the lifecycle stages relevant to the claim, including existing records and changed facts, and allows a limited case claimed only for itself.
- Current (36 words): "Score memory at several points as facts are added, changed and aged out, not in one snapshot. A single scored run cannot show a fact never stored, evicted early, buried, or used after it went stale."
- Draft (38 words): "Test the memory lifecycle stages relevant to the claim, such as adding, retrieving, updating and retiring knowledge, including existing records and changed facts. A single case, such as one new fact carried across sessions, shows only that case."
- Display name: "Test the memory stages a claim relies on" (slug kept; current "Test memory over time, not once").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## pass-rate-hides-code-efficiency (principle; no direct record)
- Conflict: its statement requires scoring efficiency separately for passing code; evaluation/3 evaluates performance as a requirement when it is part of the intended result and otherwise adds it as a diagnostic where useful.
- Current (26 words): "Code that passes its tests can still be slow, and a pass rate does not show it. Score the efficiency of passing code separately from correctness."
- Draft (38 words): "Code that passes its tests can still be slow, and a pass rate does not show it. Where performance is part of the intended result, evaluate it as a requirement; otherwise measure it as a diagnostic where useful."
- Display name: unchanged ("A pass rate hides how efficient passing code is").
- Path: direct statement edit with History at the evaluation theme closeout.

## penalise-each-defect-once (principle; no direct record)
- Conflict: its statement assigns each defect to exactly one rubric dimension; evaluation/3 avoids duplicated penalties and treating correlated evidence as independent, but lets one defect legitimately affect several dimensions, with those effects explained.
- Current (23 words): "When a rubric scores several dimensions, assign each kind of defect to exactly one of them, so one flaw is not penalised twice."
- Draft (33 words): "When a rubric scores several dimensions, avoid duplicating the same penalty or treating correlated evidence as independent. One defect may legitimately affect several dimensions; explain those effects rather than forcing it into one."
- Display name: "Avoid duplicating one defect's penalty across rubric dimensions" (slug kept; current "A rubric penalises each defect in one dimension only").
- Path: direct statement edit with History at the evaluation theme closeout.

## score-decisions-with-probabilities (pattern; no direct record)
- Conflict: its statement has every model answer discrete sub-decisions with probabilities; evaluation/3 assesses the reliability of probabilities or confidence where they matter and requires no probability output by default.
- Current (36 words): "Pose an agent's discrete sub-decisions, such as which tool comes next or whether the task is finished, as typed questions each model answers with a probability over the options. Then compare models on accuracy and calibration."
- Draft (34 words): "Where an agent's discrete sub-decisions matter, one option poses them as typed questions answered with probabilities over the options and compares models on accuracy and calibration. Probability output is not required for every agent."
- Display name: unchanged ("Score an agent's discrete decisions by their probabilities, not only the pick").
- Path: direct statement edit with History at the evaluation theme closeout.

## score-process-from-the-log (principle; no direct record)
- Conflict: its statement scores process defects such as duplicate or unused steps; evaluation/3 treats read events and repeated calls as clues, not automatic proof of waste, and adds diagnostics where useful, including ones that do not change a ranking.
- Current (39 words): "Two runs with the same outcome can differ a lot in waste and looping. Score process defects from the agent's log, such as duplicate or unused steps, beside the outcome, as a diagnostic, not a replacement for outcome grading."
- Draft (39 words): "Two runs with the same outcome can differ in waste and looping. Process signals in the agent's log, such as duplicate or unused steps, can diagnose beside the outcome; repeated reads or calls are clues, not proof of waste."
- Display name: "Read how an agent worked from its log, beside the outcome" (slug kept; current "Score how an agent worked from its log, beside whether it succeeded").
- Path: direct statement edit with History at the evaluation theme closeout.

## state-the-score-definition (principle; no direct record)
- Conflict: its statement omits how partial, skipped and missing results count and treats any changed definition as non-comparable; evaluation/3 states their treatment, keeps untested, unknown and inapplicable apart from success, and allows changed definitions reconciled or comparisons limited.
- Current (35 words): "Before reporting or comparing a score, write down its definition: what is counted, the counting unit, the denominator, the match rule and the scoring tool and version. Numbers computed under different definitions are not comparable."
- Draft (35 words): "Before reporting or comparing a score, state what is counted, the unit, denominator, match rule and tool or rubric version, and how partial, skipped, failed and missing results count. Reconcile changed definitions or limit comparisons."
- Display name: unchanged ("Write down a score's definition before reporting or comparing it").
- Path: direct statement edit with History at the evaluation theme closeout.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| obligations-before-prohibitions | principle | signed 2026-11-16T05:57:35.143Z | 32 | 38 | Doing nothing must not pass when useful work was required |
| no-weighted-composite-score | principle | signed 2026-11-16T05:57:30.634Z | 29 | 38 | Show the parts a combined score would hide |
| open-output-over-multiple-choice | principle | signed 2026-11-16T05:57:39.820Z | 31 | 36 | Score the output form real use has |
| score-final-state | principle | signed 2026-11-16T05:57:25.874Z | 27 | 39 | Score the delivered state and keep intermediate harms |
| score-decisions-as-made | principle | signed 2026-11-16T05:57:19.383Z | 39 | 37 | unchanged |
| count-feedback-rounds | principle | signed 2026-11-16T05:57:47.525Z | 27 | 36 | Count feedback rounds where effort matters |
| passing-code-still-erodes | principle | signed 2026-11-16T20:54:55.600Z | 29 | 34 | unchanged |
| trivial-baseline-beside-skewed-scores | principle | signed 2026-11-16T21:07:49.858Z | 29 | 31 | Show a trivial baseline and the misses beside skewed scores |
| evaluate-memory-over-time | principle | signed 2026-11-16T05:58:20.412Z | 36 | 38 | Test the memory stages a claim relies on |
| pass-rate-hides-code-efficiency | principle | no direct record | 26 | 38 | unchanged |
| penalise-each-defect-once | principle | no direct record | 23 | 33 | Avoid duplicating one defect's penalty across rubric dimensions |
| score-decisions-with-probabilities | pattern | no direct record | 36 | 34 | unchanged |
| score-process-from-the-log | principle | no direct record | 39 | 39 | Read how an agent worked from its log, beside the outcome |
| state-the-score-definition | principle | no direct record | 35 | 35 | unchanged |

## Scope and reconciliation
- Scope: evaluation/3's bundle holds 315 items; the reviewer's preread targeted 79 (all 15 ideas, including the loose score-decisions-with-probabilities, 38 findings and 26 techniques). This inventory read all 15 idea statements, their frontmatter and relations and every incoming relation with reason text; the other 236 items were not read for it.
- Not drafted (compatible): score-each-demand (signed; scoring each stated demand is consistent).
- freeze-memory-before-scoring is homed in evaluation/4 (pending); only its relation text toward score-decisions-as-made is queued here, for consistency with evaluation/3; its statement and evaluation/4's policy are untouched.
- Overlap with earlier queues: no slug and field here appears in the evaluation/1 or evaluation/2 drafts or metadata; those files are unchanged. evaluation/1 queues error-analysis-before-evaluators' relation to deterministic-baseline-first; this queue changes only passing-code-still-erodes' own relation to it, a separate field, and both now say code where it meets the need.
- Theme overlap: evaluation/2's per-group reporting in the what-to-score Default is carried into the rewritten Default ("Report groups, requirements or dimensions apart where a total hides a weakness"), not dropped.
- Incoming relations: none conflicts except as covered above; required-set-from-pinned-source (reworded record) and measure-checker-on-a-panel (READ record) toward obligations-before-prohibitions are unchanged.

## Bundle impacts (agreed decision records whose bundle holds a changed item)
- none

## JSON (drafts)
```json
[
 {
  "slug": "obligations-before-prohibitions",
  "draft": "Measure what a system must accomplish and what it must preserve or avoid; safety and permission requirements stay binding. Empty work earns no credit where useful work was required, though a warranted refusal or no action can succeed.",
  "display_name": "Doing nothing must not pass when useful work was required"
 },
 {
  "slug": "no-weighted-composite-score",
  "draft": "Report results by relevant group or requirement where a total would hide a weakness or trade-off. A weighted score can help if its purpose, components and weights are justified and visible and no mandatory requirement is traded away.",
  "display_name": "Show the parts a combined score would hide"
 },
 {
  "slug": "open-output-over-multiple-choice",
  "draft": "Score the agent on the kind of output it gives in real use. Offered options can hint at the answer, so they suit real discrete decisions or scoped diagnostics, not claims about open-ended or broader work.",
  "display_name": "Score the output form real use has"
 },
 {
  "slug": "score-final-state",
  "draft": "In a multi-turn run, judge what holds in the delivered result; an earlier pass does not show it works. Keep relevant intermediate obligations, regressions and harmful actions, which a later repair does not erase; ordinary revision is not failure.",
  "display_name": "Score the delivered state and keep intermediate harms"
 },
 {
  "slug": "score-decisions-as-made",
  "draft": "When a system decides as a stream goes by, grade each decision on the information available then, apart from the outcome learned later. Later evidence must not pass as known then; label simulated outcomes with their assumptions.",
  "display_name": null
 },
 {
  "slug": "count-feedback-rounds",
  "draft": "Where effort matters, count the correction rounds an agent needs, keeping failed and unfinished attempts, not only whether it ends correct. A final pass hides costly back-and-forth, but fewer rounds alone do not prove better work.",
  "display_name": "Count feedback rounds where effort matters"
 },
 {
  "slug": "passing-code-still-erodes",
  "draft": "Agent code can pass its tests while growing verbose and tangled, so a pass rate can hide it. Where maintainability matters, assess it suitably; structure measures are optional proxies, validated and with limits visible.",
  "display_name": null
 },
 {
  "slug": "trivial-baseline-beside-skewed-scores",
  "draft": "When one label dominates, a classifier can score high accuracy or F1 by always giving it. Show a suitable trivial baseline and the consequential misses and false alarms beside such rates.",
  "display_name": "Show a trivial baseline and the misses beside skewed scores"
 },
 {
  "slug": "evaluate-memory-over-time",
  "draft": "Test the memory lifecycle stages relevant to the claim, such as adding, retrieving, updating and retiring knowledge, including existing records and changed facts. A single case, such as one new fact carried across sessions, shows only that case.",
  "display_name": "Test the memory stages a claim relies on"
 },
 {
  "slug": "pass-rate-hides-code-efficiency",
  "draft": "Code that passes its tests can still be slow, and a pass rate does not show it. Where performance is part of the intended result, evaluate it as a requirement; otherwise measure it as a diagnostic where useful.",
  "display_name": null
 },
 {
  "slug": "penalise-each-defect-once",
  "draft": "When a rubric scores several dimensions, avoid duplicating the same penalty or treating correlated evidence as independent. One defect may legitimately affect several dimensions; explain those effects rather than forcing it into one.",
  "display_name": "Avoid duplicating one defect's penalty across rubric dimensions"
 },
 {
  "slug": "score-decisions-with-probabilities",
  "draft": "Where an agent's discrete sub-decisions matter, one option poses them as typed questions answered with probabilities over the options and compares models on accuracy and calibration. Probability output is not required for every agent.",
  "display_name": null
 },
 {
  "slug": "score-process-from-the-log",
  "draft": "Two runs with the same outcome can differ in waste and looping. Process signals in the agent's log, such as duplicate or unused steps, can diagnose beside the outcome; repeated reads or calls are clues, not proof of waste.",
  "display_name": "Read how an agent worked from its log, beside the outcome"
 },
 {
  "slug": "state-the-score-definition",
  "draft": "Before reporting or comparing a score, state what is counted, the unit, denominator, match rule and tool or rubric version, and how partial, skipped, failed and missing results count. Reconcile changed definitions or limit comparisons.",
  "display_name": null
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at 3ff6ff21; review/codex-review/evaluation-3-audit-2026-11-27.md)
- Accepted as unapplied candidates: the fourteen drafts above (38, 38, 36, 39, 37, 36, 34, 31, 38, 38, 33, 34, 39 and 35 words as listed), with their display names, and the eight typed metadata entries in review/evaluation-3-metadata-2026-11-27.json.
- Signed (9; ./sb propose, owner acceptance under the standing recording authorization, export, pull at the closeout; signatures intact until then): obligations-before-prohibitions, no-weighted-composite-score, open-output-over-multiple-choice, score-final-state, score-decisions-as-made, count-feedback-rounds, passing-code-still-erodes, trivial-baseline-beside-skewed-scores, evaluate-memory-over-time. Direct edits with History (5): pass-rate-hides-code-efficiency, penalise-each-defect-once, score-decisions-with-probabilities, score-process-from-the-log, state-the-score-definition.
- freeze-memory-before-scoring (evaluation/4, pending) carries one queued relation-text change only. No bundle refresh from evaluation/3; the cumulative evaluation queue is 31 drafts, 25 metadata fields and one bundle refresh (decision:context-engineering/4).
