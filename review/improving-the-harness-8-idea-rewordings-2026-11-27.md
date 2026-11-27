# improving-the-harness/8: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md (owner answer "Yes"). Targets are the active items in Coverage().items; the dropped concepts/ archives of healthy-code-breaks-less and judge-harness-changes-on-weaker-models are preserved and not edited. Signed status is read from each item's direct record (state agreed and text matching). Currently signed items go through ./sb propose and owner acceptance at the improving-the-harness theme closeout; others are direct edits with History. Signed and READ records, all live decision bundles, the agreement cache and the improving-the-harness/1 to /7 queues are unchanged. Every metadata "before" is the live repository text now; no field here is queued by an earlier queue, so live-before and post-queue-before coincide. Metadata fields are in review/improving-the-harness-8-metadata-2026-11-27.json only.

## scaffolding-expires-with-the-model (idea; signed (agreed 2026-11-16); concepts/scaffolding-expires-with-the-model.md)
- Conflict: its statement ties an aid to one model's weakness and removes it per model once that failure stops; improving-the-harness/8 keeps or changes an aid by its current purpose, task, role and configuration, evidence and total cost, a model upgrade prompting reconsideration rather than expiry.
- Current (38 words): "An aid added for one model's weakness, such as a periodic reminder or a forced tool, can constrain a stronger model. Record the failure and model each aid addresses, and remove it per model once that failure stops."
- Draft (40 words): "An aid such as a reminder, forced tool or extra agent can help in one task, role or model and constrain another. Keep, narrow, replace or retire it by current purpose, evidence and total cost; a model upgrade prompts reconsideration."
- Display name: "Keep or retire an aid by purpose and evidence, not model expiry" (slug kept; current "Harness aids expire as models change")
- Path: ./sb propose and owner acceptance at the theme closeout.

## record-why-each-instruction-exists (idea; no direct record; concepts/record-why-each-instruction-exists.md)
- Conflict: its statement (homed in context-engineering) records each line's failure and recurrence; context-engineering/2 and improving-the-harness/8 require enough rationale, with no per-line note compulsory.
- Current (39 words): "Applied to instruction files: they only grow, since a line's reason is cheap to note when added and costly to rebuild later. Record each line's failure and whether it recurred, where maintainers see it and the agent does not."
- Draft (40 words): "Applied to instruction files: they tend to grow, since a reason is cheap to note when added and costly to rebuild. Keep enough rationale where maintainers can see it, such as the need and evidence; no per-line note is required."
- Display name: "Keep enough rationale for instruction lines, for their maintainers" (slug kept; current "Record why each instruction line exists, for its maintainers")
- Path: direct statement edit with History at the theme closeout.

## compensates-for-line-per-guard (technique; no direct record; evidence/compensates-for-line-per-guard.md)
- Conflict: its statement prescribes a per-guard failure line and a removal retest at every model change; improving-the-harness/8 requires neither, and protected controls keep their own path.
- Current (30 words): "Beside each guard, hook or ruling write one line, "compensates for: <failure>, seen <date>"; when the model changes, re-test each mechanism by removing it, so the removal audit is cheap."
- Draft (33 words): "One design writes one line beside each guard, hook or ruling, "compensates for: <failure>, seen <date>", and re-tests a mechanism by removing it when the model changes; protected controls keep their own path."
- Display name: "One design writes the failure each guard compensates for beside it" (slug kept; current "Write the failure each guard compensates for beside it")
- Path: direct statement edit with History at the theme closeout.

## cut-names-return-trigger (technique; no direct record; evidence/cut-names-return-trigger.md)
- Conflict: its statement makes a return-trigger line part of every cut; it is one practice.
- Current (24 words): "When cutting a scaffold, record one line naming the model ability that made it redundant and the observed failure that would bring it back."
- Draft (26 words): "One practice records, when cutting a scaffold, one line naming the model ability that made it redundant and the observed failure that would bring it back."
- Display name: "One practice names a return trigger for each scaffold cut" (slug kept; current "Each scaffold cut names its return trigger")
- Path: direct statement edit with History at the theme closeout.

## keep-rule-only-if-untold-break-it (technique; no direct record; evidence/keep-rule-only-if-untold-break-it.md)
- Conflict: its statement reads as a general retirement threshold; it is one benchmark's filter for its constraints, not production instructions or guards.
- Current (26 words): "Triviality filter: keep a rule only if at least 70% of responses made without it break it; a rule the model already follows untold tests nothing."
- Draft (30 words): "One benchmark's triviality filter keeps a constraint only if at least 70% of responses made without it break it, since a constraint the model already follows untold tests nothing there."
- Display name: "One benchmark keeps a constraint only if responses without it break it" (slug kept; current "Keep a rule only if responses without it break it")
- Path: direct statement edit with History at the theme closeout.

## lesson-register-with-retest-date (technique; no direct record; evidence/lesson-register-with-retest-date.md)
- Conflict: its statement prescribes a register with retest dates; improving-the-harness/8 makes no register or fixed retest date compulsory, and a passed date prompts review without disabling anything.
- Current (37 words): "Register each lesson with its file, anchor text, the model that motivated it, fix type, since date and retest date; a lint check warns when the anchor has left its file or the retest date has passed."
- Draft (36 words): "One repository registers each lesson with its file, anchor text, motivating model, fix type, since date and retest date; a lint check warns when the anchor leaves its file or the retest date passes, prompting review."
- Display name: "One repository registers each lesson with its model, anchor and retest date" (slug kept; current "Register each lesson with its model, anchor and retest date")
- Path: direct statement edit with History at the theme closeout.

## model-change-triggers-harness-diet (technique; no direct record; evidence/model-change-triggers-harness-diet.md)
- Conflict: its statement makes a model bump turn scaffolding into deletion candidates; improving-the-harness/8 treats an upgrade as a reason to reconsider, not expiry.
- Current (36 words): "Async hooks log every tool use, prompt and session; at session end a check suggests harness optimization after 5 skill runs, or whenever the model changed, since a model bump makes existing scaffolding a deletion candidate."
- Draft (37 words): "One setup logs tool use, prompts and sessions with async hooks and, at session end, suggests harness optimization after 5 skill runs or whenever the model changed, treating a model change as a reason to review scaffolding."
- Display name: "In one setup, a model change prompts a review of scaffolding" (slug kept; current "A model change prompts a review of scaffolding for deletion")
- Path: direct statement edit with History at the theme closeout.

## no-plugin-arm-flags-model-defaults (technique; no direct record; evidence/no-plugin-arm-flags-model-defaults.md)
- Conflict: its statement flags a rule as a model default from passing runs without it; a missed deletion can mean insensitive tests, not model competence.
- Current (30 words): "Run the reference cases also with the instructions unloaded; a rule whose deletion went uncaught is flagged as a model default when every related grader passes every run without it."
- Draft (34 words): "One checker also runs reference cases with instructions unloaded and flags a rule as a possible model default when every related grader passes every run without it; insensitive tests can give the same result."
- Display name: "One checker flags possible model defaults with a no-instructions arm" (slug kept; current "Flag a rule as a model default with a no-instructions arm")
- Path: direct statement edit with History at the theme closeout.

## prompt-compiled-from-model-profile (technique; no direct record; evidence/prompt-compiled-from-model-profile.md)
- Conflict: its statement reads as a rule; it is one tool's thresholds.
- Current (37 words): "Probe a model's capabilities, then set prompt parts by threshold rules: few-shot benefit above 0.25 turns on at least 2 examples, below 0.08 turns them off; JSON reliability below 0.90 adds the schema and forbids extra fields."
- Draft (37 words): "One tool probes a model's capabilities, then sets prompt parts by threshold rules: few-shot benefit above 0.25 turns on at least 2 examples, below 0.08 off; JSON reliability below 0.90 adds the schema and forbids extra fields."
- Display name: "One tool compiles prompt settings from a probed model profile" (slug kept; current "Compile prompt settings from a probed model profile by threshold rules")
- Path: direct statement edit with History at the theme closeout.

## replay-rule-absent-vs-present (technique; no direct record; evidence/replay-rule-absent-vs-present.md)
- Conflict: its statement reads as the required test; it is one method, and a replay that never reaches the trigger shows nothing about the rule.
- Current (32 words): "Replay a past failure in two throwaway clones, one at the state before the fix and one with only the fix cherry-picked, with the same neutral prompt and several headless runs each."
- Draft (34 words): "One method replays a past failure in two throwaway clones, one at the state before the fix and one with only the fix cherry-picked, with the same neutral prompt and several headless runs each."
- Display name: "One method tests a lesson by replaying its task with and without it" (slug kept; current "Test a lesson by replaying its task with and without it")
- Path: direct statement edit with History at the theme closeout.

## long-prompt-worth-less-on-stronger-model (evidence; no direct record; evidence/long-prompt-worth-less-on-stronger-model.md)
- Conflict: its statement attributes a causal prompt-only gain and generalizes to stronger models; the source compares two frameworks whose other differences confound attribution (notes/items/arxiv-org-abs-2604-02547.md).
- Current (37 words): "A 16x longer system prompt changed tool choice but not validation effort; it was worth 4 pp for a newer model and about 20 pp for an older one, so prompt steering shrank as models got stronger."
- Draft (39 words): "Between two frameworks, one with a 16x longer system prompt, tool choice differed but not validation effort; the gap was 4 pp for a newer model and about 20 pp for an older one, other framework differences confounding attribution."
- Display name: "The framework score gap was smaller on a newer model in one confounded comparison" (slug kept; current "A long system prompt mattered less for the stronger model")
- Path: direct statement edit with History at the theme closeout.

## replayed-lessons-mostly-inert (evidence; no direct record; evidence/replayed-lessons-mostly-inert.md)
- Conflict: its statement omits that two replays never reached their trigger, so their non-recurrence says nothing about those lessons.
- Current (32 words): "Replaying past failures on a newer model, three of four finished tasks never failed with or without their fix; only one failure recurred, 3/3 without its lint check and 0/2 with it."
- Draft (37 words): "Replaying past failures on a newer model, three of four finished tasks never failed with or without their fix, two replays never reaching their trigger; one failure recurred, 3/3 without its lint check and 0/2 with it."
- Display name: "Most replayed lessons showed no outcome change on a newer model, two never triggered" (slug kept; current "Most replayed lessons no longer changed outcomes on a newer model")
- Path: direct statement edit with History at the theme closeout.

## per-guard-fire-and-precision (technique; no direct record; evidence/per-guard-fire-and-precision.md)
- Conflict: its statement makes a guard that never fires a removal candidate; improving-the-harness/8 says silence while an aid is active may mean it works, and protected controls keep their own path. Attached to the idea outside the preread's 51; held by the agreed verification/11 bundle (a new refresh). The body is at its cap, so the draft is 20 words.
- Current (19 words): "Report fires and precision per guard; a guard never firing, or whose fires are overridden, is a removal candidate."
- Draft (20 words): "Per-guard fires and precision prompt review; silence or overrides do not establish uselessness. Protected controls retain their separate change path."
- Display name: "Report each guard's fires and precision as a diagnostic" (slug kept; current "Report each guard's fires and precision, not a bundle score")
- Path: direct statement edit with History at the theme closeout.

## searched-workflows-model-specific (evidence; no direct record; evidence/searched-workflows-model-specific.md)
- Conflict: its statement generalizes one study's transfer loss to every searched workflow. Attached to the idea outside the preread's 51.
- Current (29 words): "Workflows found by search with one executor model scored lower when run with a different executor, so a searched workflow is specific to the model it was found with."
- Draft (29 words): "In one study, workflows found by search with one executor model scored lower when run with another; this transfer loss does not establish that searched workflows are universally model-specific."
- Display name: "Workflows searched with one model scored lower on another in one study" (slug kept; current "Workflows searched with one model scored lower on another")
- Path: direct statement edit with History at the theme closeout.

## Implementations annotation repair (typed entry; source notes unchanged)
- scaffolding-expires-with-the-model, first Implementations line (claude-com-blog-seeing-like-an-agent): a labelled policy note appended after the verbatim annotation, marking the listed designs as examples under improving-the-harness/8, with an upgrade prompting reconsideration, not expiry. No line added or moved; the first-eight window is unchanged.

## Cap simulation (store.Doc on the drafted file; Implementations and Sources line counts unchanged, Sources identical)
| Item | Counted words now | After | Cap |
|---|---|---|---|
| scaffolding-expires-with-the-model | 231 | 247 | 250 |
| record-why-each-instruction-exists | 170 | 171 | 250 |
| compensates-for-line-per-guard | 45 | 48 | 150 |
| cut-names-return-trigger | 40 | 42 | 150 |
| keep-rule-only-if-untold-break-it | 70 | 74 | 150 |
| lesson-register-with-retest-date | 75 | 74 | 150 |
| model-change-triggers-harness-diet | 43 | 44 | 150 |
| no-plugin-arm-flags-model-defaults | 58 | 62 | 150 |
| prompt-compiled-from-model-profile | 51 | 51 | 150 |
| replay-rule-absent-vs-present | 77 | 79 | 150 |
| long-prompt-worth-less-on-stronger-model | 50 | 52 | 150 |
| replayed-lessons-mostly-inert | 76 | 81 | 150 |
| per-guard-fire-and-precision | 149 | 150 | 150 |
| searched-workflows-model-specific | 45 | 45 | 150 |

## Checked and left unchanged
- Findings stated with their settings and limits (model, task and configuration effects in both directions, transfer across models, multi-agent and planning results, replay and engagement results); techniques not listed above describe one implementation; unchanged. planning-tool-helped-weak-model-only keeps its statement; its display name is corrected in the metadata file to include the cost reduction for stronger models.
- Incoming relations: exceptions-retire-by-check, pull-status-not-pushed-nudges and record-harness-version fit the approved policy; consolidate-tools-by-task, dont-prescribe-the-investigation, gates-erode-redundant-safeguards and record-why-each-instruction-exists are revised in the metadata file. record-why-each-instruction-exists' relation to exceptions-retire-by-check (applied at the verification closeout) is also revised to enough rationale and applicable reconsideration conditions, its live value being the before value. The dropped healthy-code-breaks-less and judge-harness-changes-on-weaker-models archives are not edited; their active evidence/ versions carry no relation to the idea.
- Inventory: the idea plus 56 items attached to it in any position = 1 idea, 47 findings (3 drafted), 9 techniques (9 drafted), plus the incoming record-why-each-instruction-exists (drafted, homed in context-engineering). Items attached to the idea but outside the 51 preread: fix-cards-raised-every-backbone, fresh-start-helped-weak-models, per-guard-fire-and-precision, prompt-cuts-reverse-on-hard-tasks, searched-workflows-model-specific, weak-model-ignored-loaded-prose; each checked by statement: per-guard-fire-and-precision and searched-workflows-model-specific are drafted, the others are stated with their settings and left unchanged.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| scaffolding-expires-with-the-model | idea | signed (agreed 2026-11-16) | 38 | 40 | Keep or retire an aid by purpose and evidence, not model expiry |
| record-why-each-instruction-exists | idea | no direct record | 39 | 40 | Keep enough rationale for instruction lines, for their maintainers |
| compensates-for-line-per-guard | technique | no direct record | 30 | 33 | One design writes the failure each guard compensates for beside it |
| cut-names-return-trigger | technique | no direct record | 24 | 26 | One practice names a return trigger for each scaffold cut |
| keep-rule-only-if-untold-break-it | technique | no direct record | 26 | 30 | One benchmark keeps a constraint only if responses without it break it |
| lesson-register-with-retest-date | technique | no direct record | 37 | 36 | One repository registers each lesson with its model, anchor and retest date |
| model-change-triggers-harness-diet | technique | no direct record | 36 | 37 | In one setup, a model change prompts a review of scaffolding |
| no-plugin-arm-flags-model-defaults | technique | no direct record | 30 | 34 | One checker flags possible model defaults with a no-instructions arm |
| prompt-compiled-from-model-profile | technique | no direct record | 37 | 37 | One tool compiles prompt settings from a probed model profile |
| replay-rule-absent-vs-present | technique | no direct record | 32 | 34 | One method tests a lesson by replaying its task with and without it |
| long-prompt-worth-less-on-stronger-model | evidence | no direct record | 37 | 39 | The framework score gap was smaller on a newer model in one confounded comparison |
| replayed-lessons-mostly-inert | evidence | no direct record | 32 | 37 | Most replayed lessons showed no outcome change on a newer model, two never triggered |
| per-guard-fire-and-precision | technique | no direct record | 19 | 20 | Report each guard's fires and precision as a diagnostic |
| searched-workflows-model-specific | evidence | no direct record | 29 | 29 | Workflows searched with one model scored lower on another in one study |

## Decision text and bundle impacts at the closeout
- Item-based: decision:context-engineering/2 holds record-why-each-instruction-exists; decision:harness-engineering/3 holds dont-prescribe-the-investigation; decision:harness-engineering/5 holds consolidate-tools-by-task; decision:verification/11 holds per-guard-fire-and-precision. New refreshes: harness-engineering/5, verification/11; the others are already queued.
- Citation-only text refresh: the title change updated the one citation in map/3, already queued for a title-citation refresh by improving-the-harness/5; that one refresh covers this change too.
- Overlap with the improving-the-harness/1 to /7 queues: gates-erode-redundant-safeguards. No field here is queued by an earlier queue (gates-erode-redundant-safeguards' statement was checked and left unchanged under /5; no /5 field touches its relations), so every before value is the current live text and those queues stay byte-exact.
- Earlier queues naming these items: consolidate-tools-by-task in review/harness-engineering-5-idea-rewordings-2026-11-26.md; consolidate-tools-by-task in review/harness-engineering-closeout-metadata-2026-11-26.json; dont-prescribe-the-investigation in review/harness-engineering-3-idea-rewordings-2026-11-26.md; dont-prescribe-the-investigation in review/harness-engineering-closeout-metadata-2026-11-26.json; record-why-each-instruction-exists in review/verification-11-idea-rewordings-2026-11-26.md; record-why-each-instruction-exists in review/verification-11-metadata-2026-11-26.json; scaffolding-expires-with-the-model in review/harness-engineering-closeout-metadata-2026-11-26.json; scaffolding-expires-with-the-model in review/verification-11-idea-rewordings-2026-11-26.md; scaffolding-expires-with-the-model in review/verification-11-metadata-2026-11-26.json. Each was applied at its own theme closeout; every before value here is the current post-closeout text.
- Counts: /8 has 14 drafts (1 signed, 13 direct) and 10 metadata entries. Cumulative improving-the-harness queue after /8: 94 drafts (13 signed, 81 direct), 64 metadata entries across 63 distinct fields, two historical Notes replacements, 15 refreshes.

## JSON (drafts)
```json
[
 {
  "slug": "scaffolding-expires-with-the-model",
  "draft": "An aid such as a reminder, forced tool or extra agent can help in one task, role or model and constrain another. Keep, narrow, replace or retire it by current purpose, evidence and total cost; a model upgrade prompts reconsideration.",
  "display_name": "Keep or retire an aid by purpose and evidence, not model expiry"
 },
 {
  "slug": "record-why-each-instruction-exists",
  "draft": "Applied to instruction files: they tend to grow, since a reason is cheap to note when added and costly to rebuild. Keep enough rationale where maintainers can see it, such as the need and evidence; no per-line note is required.",
  "display_name": "Keep enough rationale for instruction lines, for their maintainers"
 },
 {
  "slug": "compensates-for-line-per-guard",
  "draft": "One design writes one line beside each guard, hook or ruling, \"compensates for: <failure>, seen <date>\", and re-tests a mechanism by removing it when the model changes; protected controls keep their own path.",
  "display_name": "One design writes the failure each guard compensates for beside it"
 },
 {
  "slug": "cut-names-return-trigger",
  "draft": "One practice records, when cutting a scaffold, one line naming the model ability that made it redundant and the observed failure that would bring it back.",
  "display_name": "One practice names a return trigger for each scaffold cut"
 },
 {
  "slug": "keep-rule-only-if-untold-break-it",
  "draft": "One benchmark's triviality filter keeps a constraint only if at least 70% of responses made without it break it, since a constraint the model already follows untold tests nothing there.",
  "display_name": "One benchmark keeps a constraint only if responses without it break it"
 },
 {
  "slug": "lesson-register-with-retest-date",
  "draft": "One repository registers each lesson with its file, anchor text, motivating model, fix type, since date and retest date; a lint check warns when the anchor leaves its file or the retest date passes, prompting review.",
  "display_name": "One repository registers each lesson with its model, anchor and retest date"
 },
 {
  "slug": "model-change-triggers-harness-diet",
  "draft": "One setup logs tool use, prompts and sessions with async hooks and, at session end, suggests harness optimization after 5 skill runs or whenever the model changed, treating a model change as a reason to review scaffolding.",
  "display_name": "In one setup, a model change prompts a review of scaffolding"
 },
 {
  "slug": "no-plugin-arm-flags-model-defaults",
  "draft": "One checker also runs reference cases with instructions unloaded and flags a rule as a possible model default when every related grader passes every run without it; insensitive tests can give the same result.",
  "display_name": "One checker flags possible model defaults with a no-instructions arm"
 },
 {
  "slug": "prompt-compiled-from-model-profile",
  "draft": "One tool probes a model's capabilities, then sets prompt parts by threshold rules: few-shot benefit above 0.25 turns on at least 2 examples, below 0.08 off; JSON reliability below 0.90 adds the schema and forbids extra fields.",
  "display_name": "One tool compiles prompt settings from a probed model profile"
 },
 {
  "slug": "replay-rule-absent-vs-present",
  "draft": "One method replays a past failure in two throwaway clones, one at the state before the fix and one with only the fix cherry-picked, with the same neutral prompt and several headless runs each.",
  "display_name": "One method tests a lesson by replaying its task with and without it"
 },
 {
  "slug": "long-prompt-worth-less-on-stronger-model",
  "draft": "Between two frameworks, one with a 16x longer system prompt, tool choice differed but not validation effort; the gap was 4 pp for a newer model and about 20 pp for an older one, other framework differences confounding attribution.",
  "display_name": "The framework score gap was smaller on a newer model in one confounded comparison"
 },
 {
  "slug": "replayed-lessons-mostly-inert",
  "draft": "Replaying past failures on a newer model, three of four finished tasks never failed with or without their fix, two replays never reaching their trigger; one failure recurred, 3/3 without its lint check and 0/2 with it.",
  "display_name": "Most replayed lessons showed no outcome change on a newer model, two never triggered"
 },
 {
  "slug": "per-guard-fire-and-precision",
  "draft": "Per-guard fires and precision prompt review; silence or overrides do not establish uselessness. Protected controls retain their separate change path.",
  "display_name": "Report each guard's fires and precision as a diagnostic"
 },
 {
  "slug": "searched-workflows-model-specific",
  "draft": "In one study, workflows found by search with one executor model scored lower when run with another; this transfer loss does not establish that searched workflows are universally model-specific.",
  "display_name": "Workflows searched with one model scored lower on another in one study"
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at fe731004; review/codex-review/improving-the-harness-8-audit-2026-11-27.md)
- Accepted as unapplied candidates for the improving-the-harness theme closeout only: the 14 drafts above, with their display names, and the 10 typed metadata entries in review/improving-the-harness-8-metadata-2026-11-27.json, including the scaffolding-expires-with-the-model first Implementations line replacement.
- Signed, via ./sb propose and owner acceptance (1): scaffolding-expires-with-the-model. Direct edits with History (13): record-why-each-instruction-exists, compensates-for-line-per-guard, cut-names-return-trigger, keep-rule-only-if-untold-break-it, lesson-register-with-retest-date, model-change-triggers-harness-diet, no-plugin-arm-flags-model-defaults, prompt-compiled-from-model-profile, replay-rule-absent-vs-present, long-prompt-worth-less-on-stronger-model, replayed-lessons-mostly-inert, per-guard-fire-and-precision, searched-workflows-model-specific.
- Refreshes: new item-based harness-engineering/5 (consolidate-tools-by-task) and verification/11 (per-guard-fire-and-precision); context-engineering/2, harness-engineering/3 and map/3 already queued. The /1 to /7 queues are unchanged. Cumulative improving-the-harness queue: 94 drafts (13 signed, 81 direct), 64 metadata entries across 63 distinct fields, two historical Notes replacements, fifteen refreshes (evaluation/8, harness-engineering/3, evaluation/4, agent-memory/7, verification/6, evaluation/1, context-engineering/2, context-engineering/3, context-engineering/9, verification/7, map/3, harness-engineering/1, evaluation/3, harness-engineering/5, verification/11).
