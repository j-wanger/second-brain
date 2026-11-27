# evaluation/1: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md (owner answer "Yes"). Signed ideas go through ./sb propose and owner acceptance at the evaluation theme closeout; unsigned ones are direct statement edits with History then. Signed records, all 50 live decision bundles and the agreement cache are unchanged now. Metadata fields are in review/evaluation-1-metadata-2026-11-26.json only (not repeated here).

## error-analysis-before-evaluators (process; signed 2026-11-16T12:50:38.981Z)
- Conflict: its statement makes reading about a hundred traces, noting the first error, a counted category taxonomy and checks only for remaining categories the route to evaluators; evaluation/1 asks to read enough of the record to establish what went wrong, what was expected and what is uncertain, groups patterns only where that helps prioritize, weighing severity and exposure, fixes clear bugs when authorized and keeps regression checks, with no fixed sample count, taxonomy or per-category evaluator.
- Current (38 words): "Before building evaluators, read real traces, note the first thing that went wrong in each, and group notes into a few named failure categories. Count them; fix plain bugs directly, and build checks only for categories that remain."
- Draft (40 words): "Before turning failures into rules or checks, read enough of each record to establish what went wrong, what was expected and what remains uncertain. Group recurring patterns where that helps prioritize, weighing severity and exposure; fix clear bugs when authorized."
- Display name: "Read failures before turning them into rules" (slug kept; current "Read failures before deciding what to measure").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## label-first-unrecoverable-step (process; signed 2026-11-18T14:49:46.662Z)
- Conflict: its statement requires one root cause from a fixed list at the earliest unrecovered step; evaluation/1 treats diagnosis as an evidence-based explanation that keeps the first mistake, first visible symptom and point beyond recovery apart, allows several, disputed or unknown causes, and checks a label's reliability before consequential reliance, with no single-cause label or fixed taxonomy required.
- Current (40 words): "Applied to one failed run: label the earliest step the run never recovers from, if any, not the first error, with one root cause from a fixed list. Errors the run recovers from, and later symptoms, are not the cause."
- Draft (38 words): "Applied to one failed run: explain the failure from cited events, keeping the first mistake, first visible symptom and point beyond recovery apart. Allow several, disputed or unknown causes, and check a label's reliability before relying on it."
- Display name: "Diagnose a failed run from its cited events" (slug kept; current "Blame a failed run on the first step it never recovers from").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## separate-retrieval-from-use (principle; signed 2026-11-16T05:56:41.205Z)
- Conflict: its statement splits only finding from using, applied when an agent fails; evaluation/1 separates finding, receiving, using and benefiting where information matters, treats a citation, identifier or activation message as a clue, not proof, and judges the resulting work, since remembered advice can be wrong or harmful.
- Current (27 words): "When an agent fails, check first whether it found the needed information and then whether it used it. "Never read" and "read and ignored" need different fixes."
- Draft (39 words): "When information matters to a task, check as relevant whether the agent found it, received it, used it correctly and benefited. A citation or file-open event is a clue, not proof of use, and following remembered advice can harm."
- Display name: "Judge finding, receiving, using and benefiting apart" (slug kept; current "Score finding separately from using").
- Path: ./sb propose at the evaluation theme closeout; the signed record stays until owner acceptance.

## bad-runs-become-regression-cases (principle; no direct record)
- Conflict: its statement turns any run that went wrong into a test case; evaluation/1 keeps confirmed failures as repeatable cases with expected outcomes grounded in the requirements, keeps uncertain observations as candidates, and treats familiar-case replays as regression protection, not alone evidence for broader claims.
- Current (21 words): "Turn real runs of an agent or LLM app that went wrong into test cases, and re-run later versions against them."
- Draft (38 words): "Turn confirmed bad runs of an agent or LLM app into repeatable cases with expected outcomes grounded in the requirements, and re-run later versions against them. Keep uncertain observations as candidates; replays alone do not support broader claims."
- Display name: "Turn confirmed bad runs into regression cases" (slug kept; current "Turn bad real runs into test cases and re-run them").
- Path: direct statement edit with History at the evaluation theme closeout.

## structured-synthetic-eval-inputs (principle; no direct record)
- Conflict: its statement limits synthetic dimensions to targeting failures and rules out asking a model for queries; evaluation/1 lets synthetic cases explore meaningful dimensions, boundaries and combinations real records do not cover, checks their realism and expected outcomes, and lets a model help draft them with no mandatory process or format.
- Current (31 words): "Build synthetic eval inputs over dimensions chosen to target failures, not by asking a model for test queries. Unstructured generation gives generic, repetitive, happy-path cases that miss the failures that matter."
- Draft (36 words): "Build synthetic eval inputs over meaningful dimensions, boundaries and combinations that real records do not cover, and check their realism and expected outcomes. A model can help draft them; unstructured generation tends toward generic, happy-path cases."
- Display name: "Build synthetic eval inputs over chosen dimensions" (slug kept; current "Build synthetic eval inputs over failure-targeted dimensions").
- Path: direct statement edit with History at the evaluation theme closeout.

## two-step-synthetic-inputs (technique; no direct record)
- Conflict: its statement prescribes a two-step generation process; evaluation/1 requires no mandatory two-step generation process or format.
- Current (34 words): "Generate synthetic eval inputs in two steps: first tuples over dimensions chosen to target failures, then a separate prompt that turns each tuple into a query. Generating both in one step gives repetitive phrasing."
- Draft (36 words): "One way to generate synthetic eval inputs: first tuples over chosen dimensions, then a separate prompt that phrases each tuple as a query. Generating both in one step gave repetitive phrasing; no fixed sequence is required."
- Display name: unchanged ("Generate synthetic eval inputs from dimension tuples, then phrase them").
- Path: direct statement edit with History at the evaluation theme closeout.

## approved-observation-to-regression-case (technique; no direct record)
- Conflict: its statement makes a user's approval of each observation the condition for a regression case; evaluation/1 lets capture, drafting and maintenance proceed within existing authority, with no owner approval for every case, while keeping uncertain observations as candidates.
- Current (27 words): "Capture real skill use as observations and turn each into a candidate regression case, written only after the user approves the specific observation and the shown candidate."
- Draft (36 words): "Capture real skill use as observations and turn each into a candidate regression case, added once confirmed with an agreed expected outcome. The source had the user approve each one; per-case approval is optional, not required."
- Display name: "Real use becomes a regression case once confirmed" (slug kept; current "Real use becomes a regression case only after approval").
- Path: direct statement edit with History at the evaluation theme closeout.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| error-analysis-before-evaluators | process | signed 2026-11-16T12:50:38.981Z | 38 | 40 | Read failures before turning them into rules |
| label-first-unrecoverable-step | process | signed 2026-11-18T14:49:46.662Z | 40 | 38 | Diagnose a failed run from its cited events |
| separate-retrieval-from-use | principle | signed 2026-11-16T05:56:41.205Z | 27 | 39 | Judge finding, receiving, using and benefiting apart |
| bad-runs-become-regression-cases | principle | no direct record | 21 | 38 | Turn confirmed bad runs into regression cases |
| structured-synthetic-eval-inputs | principle | no direct record | 31 | 36 | Build synthetic eval inputs over chosen dimensions |
| two-step-synthetic-inputs | technique | no direct record | 34 | 36 | unchanged |
| approved-observation-to-regression-case | technique | no direct record | 27 | 36 | Real use becomes a regression case once confirmed |

## Flagged, not drafted
- Implementation lines quoting sources (e.g. error-analysis-before-evaluators' hook-bypass and push-protection lines, label-first-unrecoverable-step's fixed-category benchmarks) report what sources do; they are not rewritten.
- Aliases "failure taxonomy" (error-analysis-before-evaluators) and "root-cause localization" (label-first-unrecoverable-step) name search terms, not requirements; kept.
- The other 16 attached techniques are options conditional under evaluation/1, not mandates; their statements do not conflict (final-context-only-from-read-files and activation-code-proves-read describe specific harness designs; cannot-determine-over-speculative-cause and failure-record-with-rejected-label already allow an unknown cause).
- grow-the-harness-from-agent-asks is homed in improving-the-harness/1 (pending); only its relation text toward error-analysis-before-evaluators is queued, its statement and that decision's policy untouched.

## Bundle impacts (agreed decision records whose bundle holds a changed item)
- decision:context-engineering/4: build-on-what-the-workspace-holds (statement unchanged; bundle refresh queued for the evaluation theme closeout)

## JSON (drafts)
```json
[
 {
  "slug": "error-analysis-before-evaluators",
  "draft": "Before turning failures into rules or checks, read enough of each record to establish what went wrong, what was expected and what remains uncertain. Group recurring patterns where that helps prioritize, weighing severity and exposure; fix clear bugs when authorized.",
  "display_name": "Read failures before turning them into rules"
 },
 {
  "slug": "label-first-unrecoverable-step",
  "draft": "Applied to one failed run: explain the failure from cited events, keeping the first mistake, first visible symptom and point beyond recovery apart. Allow several, disputed or unknown causes, and check a label's reliability before relying on it.",
  "display_name": "Diagnose a failed run from its cited events"
 },
 {
  "slug": "separate-retrieval-from-use",
  "draft": "When information matters to a task, check as relevant whether the agent found it, received it, used it correctly and benefited. A citation or file-open event is a clue, not proof of use, and following remembered advice can harm.",
  "display_name": "Judge finding, receiving, using and benefiting apart"
 },
 {
  "slug": "bad-runs-become-regression-cases",
  "draft": "Turn confirmed bad runs of an agent or LLM app into repeatable cases with expected outcomes grounded in the requirements, and re-run later versions against them. Keep uncertain observations as candidates; replays alone do not support broader claims.",
  "display_name": "Turn confirmed bad runs into regression cases"
 },
 {
  "slug": "structured-synthetic-eval-inputs",
  "draft": "Build synthetic eval inputs over meaningful dimensions, boundaries and combinations that real records do not cover, and check their realism and expected outcomes. A model can help draft them; unstructured generation tends toward generic, happy-path cases.",
  "display_name": "Build synthetic eval inputs over chosen dimensions"
 },
 {
  "slug": "two-step-synthetic-inputs",
  "draft": "One way to generate synthetic eval inputs: first tuples over chosen dimensions, then a separate prompt that phrases each tuple as a query. Generating both in one step gave repetitive phrasing; no fixed sequence is required.",
  "display_name": null
 },
 {
  "slug": "approved-observation-to-regression-case",
  "draft": "Capture real skill use as observations and turn each into a candidate regression case, added once confirmed with an agreed expected outcome. The source had the user approve each one; per-case approval is optional, not required.",
  "display_name": "Real use becomes a regression case once confirmed"
 }
]
```
