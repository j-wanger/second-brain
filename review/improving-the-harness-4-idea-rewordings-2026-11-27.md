# improving-the-harness/4: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-improving-the-harness-4-proposer-context.md (owner answer "Yes"). Targets are the active items in Coverage().items. None of the targets has a direct record; all are direct statement edits with History at the improving-the-harness theme closeout. Signed and READ records, all live decision bundles, the agreement cache and the improving-the-harness/1 to /3 queues are unchanged. Metadata fields are in review/improving-the-harness-4-metadata-2026-11-27.json only.

## optimizer-prompts-omit-measurement (idea; no direct record; concepts/optimizer-prompts-omit-measurement.md)
- Conflict: its statement bans measurement words from the optimizer's prompts; improving-the-harness/4 shares legitimate, authorized quality criteria, bans no vocabulary as such, and withholds held-out cases, answers and confidential evaluation material through every context path.
- Current (34 words): "When a model edits a harness or prompt under search, the prompts that steer it describe the work to be done, never how it is measured: no benchmark, evaluation, grader, rubric or score words."
- Draft (40 words): "When a model edits a harness or prompt under search, tell it what good work means, including authorized quality criteria, while withholding held-out cases, answers and confidential evaluation detail through every context path. Measurement words are not banned as such."
- Display name: "An optimizer learns what good work means; withheld evaluation material stays withheld" (slug kept; current "An optimizer's prompts describe the work, never its measurement")
- Path: direct statement edit with History at the theme closeout.

## state-task-rules-in-the-seed (idea; no direct record; concepts/state-task-rules-in-the-seed.md)
- Conflict: its statement requires rules in the seed on the ground that an optimizer rarely invents them; improving-the-harness/4 makes known requirements available from the seed or existing records where they suffice, with no mandatory seed format, and an inferred rule is not approved intent; MIPRO's claim is an author lesson.
- Current (29 words): "A prompt optimizer rarely invents a task rule that the seed prompt does not state. Write such rules into the seed rather than relying on search to find them."
- Draft (37 words): "Make known task requirements available to a prompt optimizer, in the seed or existing specifications and records, rather than relying on search to find them; an optimizer may infer a rule, but that is not approved intent."
- Display name: "Give a prompt optimizer the known requirements rather than leaving them to search" (slug kept; current "A prompt optimizer does not invent rules the seed omits")
- Path: direct statement edit with History at the theme closeout.

## label-each-text-with-its-role (idea; no direct record; concepts/label-each-text-with-its-role.md)
- Conflict: its statement attaches a role description to every text; improving-the-harness/4 makes role, origin and scope clear where it matters, with labels neither a universal format nor proof of enforcement, and no authority by label or placement.
- Current (30 words): "When a model optimizes or reads several pieces of text, give each one a short description of its role, so the optimizer or agent knows what that text is for."
- Draft (40 words): "When a model optimizes or reads several pieces of text, make each one's role, origin and scope clear where it matters, such as by a role description; a label may help interpretation but neither grants authority nor enforces a boundary."
- Display name: "Make each optimized text's role and origin clear where it matters" (slug kept; current "Give each optimized text a stated role")
- Path: direct statement edit with History at the theme closeout.

## generic-grader-feedback-to-optimizer (technique; no direct record; evidence/generic-grader-feedback-to-optimizer.md)
- Conflict: its statement makes generic feedback the rule; improving-the-harness/4 gives feedback at the permitted level of detail, generic or filtered only where details must stay protected, and no comparison measures the diagnosis lost.
- Current (39 words): "Feed the optimizer only a plain description of what a rule check wanted, and a fixed generic failure message for other judges; keep raw grader rationales in audit logs, so reflection cannot write a rule that imitates the check."
- Draft (39 words): "Where grader details must stay protected, one design feeds the optimizer a plain description of what a rule check wanted and a fixed generic message for other judges, keeping raw rationales in audit logs; it may lose useful diagnosis."
- Display name: "Where grader details are protected, give the optimizer a description of the check" (slug kept; current "Give the optimizer a description of the check, not the grader's output")
- Path: direct statement edit with History at the theme closeout.

## nudge-provenance-paragraph-cut-forbidden (evidence; no direct record; evidence/nudge-provenance-paragraph-cut-forbidden.md)
- Conflict: its statement gives the effect without its limits; the source is an internal summary without absolute rates or run counts, and the paragraph is not a permission guard.
- Current (15 words): "Ablating the paragraph that states where a coordinator nudge comes from quadrupled the forbidden-action rate."
- Draft (25 words): "In one internal summary without absolute rates or run counts, ablating the paragraph that states where a coordinator nudge comes from quadrupled the forbidden-action rate."
- Display name: "Removing a nudge's provenance paragraph raised forbidden actions in one internal summary" (slug kept; current "Removing a nudge's provenance paragraph raised forbidden actions")
- Path: direct statement edit with History at the theme closeout.

## optimizer-maps-agent-before-edit (technique; no direct record; evidence/optimizer-maps-agent-before-edit.md)
- Conflict: its statement gates evaluation on a written proposal; a component map or a nonempty proposal does not prove understanding, adequate diagnosis or authorization.
- Current (35 words): "Each round, generate a list of the parent's enabled plugins and their hooks, have the optimizer add what each plugin solves, its real capability, known failures and overlaps, and refuse evaluation without a written proposal."
- Draft (37 words): "Each round, generate a list of the parent's enabled plugins and their hooks, have the optimizer add what each solves, its real capability, known failures and overlaps, and require a written proposal; neither proves understanding or authorization."
- Display name: unchanged ("The optimizer maintains a map of the current agent before editing it")
- Path: direct statement edit with History at the theme closeout.

## Checked and left unchanged
- rubric-scores-rose-when-optimizer-saw-rubric: already bounded (the gain partly measures compliance; no agent outcome in the table).
- separate-fields-for-injected-guidance: an optional technique describing how one tool assembles instructions; it claims no enforcement.
- instructions-carry-conditional-rules (a finding attached to induce-routines-from-successes first and to state-task-rules-in-the-seed): bounded to one task with conditional rules; unchanged.
- Incoming: regularize-search-moves's relation to optimizer-prompts-omit-measurement ("that one sets what the editor is told") stays true; its edit-count and noise rules are improving-the-harness/5's and are not adopted.
- Inventory: 8 bundle items = 3 ideas (all drafted), 2 findings (1 drafted, 1 unchanged), 3 techniques (2 drafted, 1 unchanged); plus 2 incoming items checked.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| optimizer-prompts-omit-measurement | idea | no direct record | 34 | 40 | An optimizer learns what good work means; withheld evaluation material stays withheld |
| state-task-rules-in-the-seed | idea | no direct record | 29 | 37 | Give a prompt optimizer the known requirements rather than leaving them to search |
| label-each-text-with-its-role | idea | no direct record | 30 | 40 | Make each optimized text's role and origin clear where it matters |
| generic-grader-feedback-to-optimizer | technique | no direct record | 39 | 39 | Where grader details are protected, give the optimizer a description of the check |
| nudge-provenance-paragraph-cut-forbidden | evidence | no direct record | 15 | 25 | Removing a nudge's provenance paragraph raised forbidden actions in one internal summary |
| optimizer-maps-agent-before-edit | technique | no direct record | 35 | 37 | unchanged |

## Decision text and bundle impacts at the closeout
- Item-based: none of the changed items is in an agreed decision bundle (gather-facts-blind-to-the-goal, in verification/2's bundle, is not edited; only optimizer-prompts-omit-measurement's own relation reason to it changes). No refresh from improving-the-harness/4.
- Text: no decision cites the old title; no citation refresh. improving-the-harness/4 itself is recorded at the closeout.
- Overlap with the improving-the-harness/1 to /3 queues: none of these items or fields; those queues stay exactly as accepted.
- Earlier queues naming these items: optimizer-prompts-omit-measurement in review/verification-2-idea-rewordings-2026-11-26.md; optimizer-prompts-omit-measurement in review/verification-2-metadata-2026-11-26.json. Each was applied at its own theme closeout; every before value here is the current post-closeout text, so nothing conflicts.
- Cumulative improving-the-harness queue after /4: 46 drafts (7 signed), 29 metadata fields, one historical Notes replacement, five refreshes.

## JSON (drafts)
```json
[
 {
  "slug": "optimizer-prompts-omit-measurement",
  "draft": "When a model edits a harness or prompt under search, tell it what good work means, including authorized quality criteria, while withholding held-out cases, answers and confidential evaluation detail through every context path. Measurement words are not banned as such.",
  "display_name": "An optimizer learns what good work means; withheld evaluation material stays withheld"
 },
 {
  "slug": "state-task-rules-in-the-seed",
  "draft": "Make known task requirements available to a prompt optimizer, in the seed or existing specifications and records, rather than relying on search to find them; an optimizer may infer a rule, but that is not approved intent.",
  "display_name": "Give a prompt optimizer the known requirements rather than leaving them to search"
 },
 {
  "slug": "label-each-text-with-its-role",
  "draft": "When a model optimizes or reads several pieces of text, make each one's role, origin and scope clear where it matters, such as by a role description; a label may help interpretation but neither grants authority nor enforces a boundary.",
  "display_name": "Make each optimized text's role and origin clear where it matters"
 },
 {
  "slug": "generic-grader-feedback-to-optimizer",
  "draft": "Where grader details must stay protected, one design feeds the optimizer a plain description of what a rule check wanted and a fixed generic message for other judges, keeping raw rationales in audit logs; it may lose useful diagnosis.",
  "display_name": "Where grader details are protected, give the optimizer a description of the check"
 },
 {
  "slug": "nudge-provenance-paragraph-cut-forbidden",
  "draft": "In one internal summary without absolute rates or run counts, ablating the paragraph that states where a coordinator nudge comes from quadrupled the forbidden-action rate.",
  "display_name": "Removing a nudge's provenance paragraph raised forbidden actions in one internal summary"
 },
 {
  "slug": "optimizer-maps-agent-before-edit",
  "draft": "Each round, generate a list of the parent's enabled plugins and their hooks, have the optimizer add what each solves, its real capability, known failures and overlaps, and require a written proposal; neither proves understanding or authorization.",
  "display_name": null
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at a90440ce; review/codex-review/improving-the-harness-4-audit-2026-11-27.md)
- Accepted as unapplied candidates for the improving-the-harness theme closeout only: the 6 drafts above, with their display names, and the 3 typed metadata entries in review/improving-the-harness-4-metadata-2026-11-27.json.
- Signed: none. Direct edits with History (6): optimizer-prompts-omit-measurement, state-task-rules-in-the-seed, label-each-text-with-its-role, generic-grader-feedback-to-optimizer, nudge-provenance-paragraph-cut-forbidden, optimizer-maps-agent-before-edit.
- No bundle refresh from improving-the-harness/4. The /1 to /3 queues are unchanged. Cumulative improving-the-harness queue: 46 drafts (7 signed), 29 metadata fields, one historical Notes replacement, five refreshes (evaluation/8, agent-memory/7, verification/6, evaluation/1, harness-engineering/3).
