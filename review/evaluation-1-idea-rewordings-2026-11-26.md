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
- Draft (37 words): "Applied to one failed run: explain the failure from cited events, keeping the first mistake, first visible symptom and point beyond recovery apart. Allow several, disputed or unknown causes, and check a label's reliability before consequential reliance."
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
- Draft (39 words): "Where feasible, turn confirmed bad runs of an agent or LLM app into repeatable cases with expected outcomes grounded in the requirements, and re-run later versions. Keep uncertain observations as candidates; familiar replays alone do not establish broader claims."
- Display name: "Turn confirmed bad runs into regression cases" (slug kept; current "Turn bad real runs into test cases and re-run them").
- Path: direct statement edit with History at the evaluation theme closeout.

## structured-synthetic-eval-inputs (principle; no direct record)
- Conflict: its statement limits synthetic dimensions to targeting failures and rules out asking a model for queries; evaluation/1 lets synthetic cases explore meaningful dimensions, boundaries and combinations real records do not cover, checks their realism and expected outcomes, and lets a model help draft them with no mandatory process or format.
- Current (31 words): "Build synthetic eval inputs over dimensions chosen to target failures, not by asking a model for test queries. Unstructured generation gives generic, repetitive, happy-path cases that miss the failures that matter."
- Draft (29 words): "Build synthetic eval inputs over meaningful dimensions, boundaries and combinations that real records do not cover, and check their realism and expected outcomes. A model can help draft them."
- Display name: "Build synthetic eval inputs over chosen dimensions" (slug kept; current "Build synthetic eval inputs over failure-targeted dimensions").
- Path: direct statement edit with History at the evaluation theme closeout.

## two-step-synthetic-inputs (technique; no direct record)
- Conflict: its statement prescribes a two-step generation process; evaluation/1 requires no mandatory two-step generation process or format.
- Current (34 words): "Generate synthetic eval inputs in two steps: first tuples over dimensions chosen to target failures, then a separate prompt that turns each tuple into a query. Generating both in one step gives repetitive phrasing."
- Draft (32 words): "One optional recipe for synthetic eval inputs: first tuples over chosen dimensions, then a separate prompt that phrases each tuple as a query. Its source claims, unmeasured, that one-step generation repeats phrasing."
- Display name: unchanged ("Generate synthetic eval inputs from dimension tuples, then phrase them").
- Path: direct statement edit with History at the evaluation theme closeout.

## activation-code-proves-read (technique; no direct record)
- Conflict: its name and statement say a returned code proves the body was read and shows the right body was in context; evaluation/1 treats an activation message or copied identifier as a clue, not proof that the agent received the full text or used it correctly.
- Current (28 words): "Plant a random activation code in each instruction body and require the task answer to include it, so a correct answer shows the right body was in context."
- Draft (39 words): "Plant a random activation code in each instruction body and require the task answer to include it. A returned code is a clue that the marker was available, not proof the full body was delivered, read or correctly used."
- Display name: "A returned activation code is a clue to availability" (slug kept; current "A planted activation code proves the body was read").
- Path: direct statement edit with History at the evaluation theme closeout.

## final-context-only-from-read-files (technique; no direct record)
- Conflict: its statement gives one source benchmark's contract (at least 3 reads, unread final files rejected) as a general imperative; evaluation/1 separates finding, receiving and using information and treats a file-open event as possibly partial delivery, not proof the needed text arrived.
- Current (39 words): "Refuse the agent's final action until it has read at least 3 files, and reject any final file it never read, moving it to a separate suggested-unread list, so the answer context is a subset of what was read."
- Draft (37 words): "In one source benchmark's contract, the agent's final action waits until it has read at least 3 files, and an unread final file moves to a suggested-unread list. Reads show access, not that needed text was delivered."
- Display name: "One benchmark limits the final answer to files the agent read" (slug kept; current "The final answer may cite only files the agent read").
- Path: direct statement edit with History at the evaluation theme closeout.

## approved-observation-to-regression-case (technique; no direct record)
- Conflict: its statement makes a user's approval of each observation the condition for a regression case; evaluation/1 lets capture, drafting and maintenance proceed within existing authority, with no owner approval for every case, while keeping uncertain observations as candidates.
- Current (27 words): "Capture real skill use as observations and turn each into a candidate regression case, written only after the user approves the specific observation and the shown candidate."
- Draft (39 words): "Capture real skill use as observations and keep each as a candidate regression case now. Treat it as established only once the failure is confirmed and its expected outcome is grounded in the requirements; per-case user approval is optional."
- Display name: "Real use becomes a regression case once confirmed" (slug kept; current "Real use becomes a regression case only after approval").
- Path: direct statement edit with History at the evaluation theme closeout.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| error-analysis-before-evaluators | process | signed 2026-11-16T12:50:38.981Z | 38 | 40 | Read failures before turning them into rules |
| label-first-unrecoverable-step | process | signed 2026-11-18T14:49:46.662Z | 40 | 37 | Diagnose a failed run from its cited events |
| separate-retrieval-from-use | principle | signed 2026-11-16T05:56:41.205Z | 27 | 39 | Judge finding, receiving, using and benefiting apart |
| bad-runs-become-regression-cases | principle | no direct record | 21 | 39 | Turn confirmed bad runs into regression cases |
| structured-synthetic-eval-inputs | principle | no direct record | 31 | 29 | Build synthetic eval inputs over chosen dimensions |
| two-step-synthetic-inputs | technique | no direct record | 34 | 32 | unchanged |
| activation-code-proves-read | technique | no direct record | 28 | 39 | A returned activation code is a clue to availability |
| final-context-only-from-read-files | technique | no direct record | 39 | 37 | One benchmark limits the final answer to files the agent read |
| approved-observation-to-regression-case | technique | no direct record | 27 | 39 | Real use becomes a regression case once confirmed |

## Flagged, not drafted
- Implementation lines quoting sources (e.g. error-analysis-before-evaluators' hook-bypass and push-protection lines, label-first-unrecoverable-step's fixed-category benchmarks) report what sources do; they are not rewritten.
- Aliases "failure taxonomy" (error-analysis-before-evaluators) and "root-cause localization" (label-first-unrecoverable-step) name search terms, not requirements; kept.
- Scope: evaluation/1's bundle holds 177 items (5 ideas, 101 techniques, 71 evidence); the reviewer's preread targeted 46 of them (the 5 ideas, 18 techniques and 23 evidence items). This inventory reads all 5 ideas, the 18 targeted techniques and the incoming relations of the 5 ideas; the other 83 techniques and 48 evidence items were not read for this inventory.
- The other 14 techniques in the targeted preread are options conditional under evaluation/1, not mandates, and their statements were read without a conflict found (cannot-determine-over-speculative-cause and failure-record-with-rejected-label already allow an unknown cause).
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
  "draft": "Applied to one failed run: explain the failure from cited events, keeping the first mistake, first visible symptom and point beyond recovery apart. Allow several, disputed or unknown causes, and check a label's reliability before consequential reliance.",
  "display_name": "Diagnose a failed run from its cited events"
 },
 {
  "slug": "separate-retrieval-from-use",
  "draft": "When information matters to a task, check as relevant whether the agent found it, received it, used it correctly and benefited. A citation or file-open event is a clue, not proof of use, and following remembered advice can harm.",
  "display_name": "Judge finding, receiving, using and benefiting apart"
 },
 {
  "slug": "bad-runs-become-regression-cases",
  "draft": "Where feasible, turn confirmed bad runs of an agent or LLM app into repeatable cases with expected outcomes grounded in the requirements, and re-run later versions. Keep uncertain observations as candidates; familiar replays alone do not establish broader claims.",
  "display_name": "Turn confirmed bad runs into regression cases"
 },
 {
  "slug": "structured-synthetic-eval-inputs",
  "draft": "Build synthetic eval inputs over meaningful dimensions, boundaries and combinations that real records do not cover, and check their realism and expected outcomes. A model can help draft them.",
  "display_name": "Build synthetic eval inputs over chosen dimensions"
 },
 {
  "slug": "two-step-synthetic-inputs",
  "draft": "One optional recipe for synthetic eval inputs: first tuples over chosen dimensions, then a separate prompt that phrases each tuple as a query. Its source claims, unmeasured, that one-step generation repeats phrasing.",
  "display_name": null
 },
 {
  "slug": "activation-code-proves-read",
  "draft": "Plant a random activation code in each instruction body and require the task answer to include it. A returned code is a clue that the marker was available, not proof the full body was delivered, read or correctly used.",
  "display_name": "A returned activation code is a clue to availability"
 },
 {
  "slug": "final-context-only-from-read-files",
  "draft": "In one source benchmark's contract, the agent's final action waits until it has read at least 3 files, and an unread final file moves to a suggested-unread list. Reads show access, not that needed text was delivered.",
  "display_name": "One benchmark limits the final answer to files the agent read"
 },
 {
  "slug": "approved-observation-to-regression-case",
  "draft": "Capture real skill use as observations and keep each as a candidate regression case now. Treat it as established only once the failure is confirmed and its expected outcome is grounded in the requirements; per-case user approval is optional.",
  "display_name": "Real use becomes a regression case once confirmed"
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-26 at 31d4564d; review/codex-review/evaluation-1-audit-2026-11-26.md)
- Accepted as unapplied candidates: the nine drafts above (40, 37, 39, 39, 29, 32, 39, 37 and 39 words as listed), with their display names, and the twelve metadata entries in review/evaluation-1-metadata-2026-11-26.json.
- Signed (./sb propose, owner acceptance, export, pull at the closeout; signatures intact until then): error-analysis-before-evaluators, label-first-unrecoverable-step, separate-retrieval-from-use. Direct edits with History: bad-runs-become-regression-cases, structured-synthetic-eval-inputs, two-step-synthetic-inputs, activation-code-proves-read, final-context-only-from-read-files, approved-observation-to-regression-case.
- Bundle refreshes: decision:context-engineering/4 (build-on-what-the-workspace-holds); one queued from evaluation/1.
