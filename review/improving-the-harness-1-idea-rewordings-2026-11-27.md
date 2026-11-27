# improving-the-harness/1: governing-idea rewordings and metadata inventory (2026-11-27)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md (owner answer "Yes"). Signed ideas go through ./sb propose and owner acceptance at the improving-the-harness theme closeout; unsigned ones are direct statement edits with History then. Signed and READ records, all live decision bundles and the agreement cache are unchanged now. Metadata fields are in review/improving-the-harness-1-metadata-2026-11-27.json only (not repeated here).

## close-the-production-loop (process; no direct record)
- Conflict: its statement makes capture automatic only and makes a second independent occurrence the entry to a trial; improving-the-harness/1 captures signals reliably from existing records and attributed reports, keeps the owner's level A or B containment response and weighs other work by consequence without a two-occurrence rule.
- Current (39 words): "Capture real-use failures automatically only: rework, escaped defects, agents acting against signed-off rules. One occurrence is a note and a second independent one earns a trial; one credible irreversible or compounding failure starts containment and a trial at once."
- Draft (37 words): "Capture real-use signals reliably, from existing records and attributed reports, automating where that helps. One credible irreversible or compounding failure starts containment and investigation or a bounded trial; weigh other signals by consequence, recurrence, benefit and cost."
- Display name: "Capture real-use signals reliably; contain one credible irreversible or compounding failure at once and weigh the rest by consequence" (slug kept; current "Real-use failures are captured automatically; a second independent one, or one credible irreversible or compounding failure, earns a trial")
- Path: direct statement edit with History at the theme closeout.

## grow-the-harness-from-agent-asks (process; no direct record)
- Conflict: its statement builds each ask; improving-the-harness/1 treats a request as evidence of a need, checks what already exists, and builds, adapts, defers or declines by need and expected value.
- Current (40 words): "Build the harness an agent checks its work with (tools to run and test code, context on booting it, rules) as needs appear: ask the agent in real sessions what it needs, and build each ask, not all up front."
- Draft (37 words): "Grow the harness an agent checks its work with (tools, context, rules) from real needs: ask the agent what it lacked, checking what already exists, then build, adapt, defer or decline each request by need and value."
- Display name: "Grow the agent's verification harness from its asks, judged by need" (slug kept; current "Grow the agent's verification harness one ask at a time")
- Path: direct statement edit with History at the theme closeout.

## fix-the-class-at-a-shared-point (principle; signed (agreed 2026-11-17))
- Conflict: its statement fixes every recurring class once at the shared point instead of case by case; improving-the-harness/1 uses a shared repair only where cases truly share a cause and it helps, and accepts local, coordinated or temporary fixes; similar symptoms are clues, not proof.
- Current (36 words): "When one failure class recurs across many cases, fix it once at the shared point every case passes through, such as a common helper or runner, instead of case by case, where each fix is re-derived."
- Draft (38 words): "When cases truly share a cause, a repair at a shared point they pass through, such as a common helper or runner, can fix them once. Similar symptoms are clues, not proof; local or coordinated fixes remain valid."
- Display name: "Fix a shared cause once, where its cases pass through" (slug kept; current "Fix a recurring failure class once, where every case passes through")
- Path: ./sb propose and owner acceptance at the theme closeout.

## localize-the-edit-site (process; signed (agreed 2026-11-17))
- Conflict: its statement requires a failing-versus-passing contrast and edits only there; improving-the-harness/1 uses diagnosis to focus edits with no mandatory technique and prefers the smallest coherent change, allowing a broader rewrite or removal when justified.
- Current (38 words): "Applied to choosing the edit: locate the part of the skill or prompt behind a failure by contrasting actions in failing and passing runs, and edit only there. Rewrites from whole-run feedback fix one task and break others."
- Draft (40 words): "Before editing a skill or prompt, locate the part behind a failure where feasible; contrasting failing and passing runs is one aid. Prefer the smallest coherent edit, broader when justified, since whole-run rewrites can fix one task and break others."
- Display name: unchanged ("Locate the part behind a failure before editing it")
- Path: ./sb propose and owner acceptance at the theme closeout.

## fix-where-replicates-diverge (technique; no direct record; active file evidence/fix-where-replicates-diverge.md, not the dropped concepts/ archive)
- Conflict: its statement treats divergence as the point to fix and uniform behaviour as set by the harness; improving-the-harness/1 says run divergence does not itself prove a defect or its cause and identical behaviour can still be wrong.
- Current (27 words): "Where all runs act alike, the harness already sets the behaviour; where they diverge, it leaves a decision to chance, and that point is what to fix."
- Draft (35 words): "Where replicate runs diverge, the harness may leave a decision to chance, making that point a candidate to inspect. Divergence does not prove a defect, and runs that all act alike can still be wrong."
- Display name: "Inspect where replicate runs diverge" (slug kept; current "Fix the harness where replicate runs diverge")
- Path: direct statement edit with History at the theme closeout.

## action-spectrum-fault-localization (technique; no direct record)
- Conflict: its ranking is correlational; improving-the-harness/1 treats correlation as a clue, not a cause.
- Current (38 words): "Treat actions as statements and runs as tests; score each action with Ochiai, so actions common in failing runs and specific to them rank high and routine actions such as reading files rank low; take the top 10."
- Draft (37 words): "Treat actions as statements and runs as tests; score each action with Ochiai, so actions common in and specific to failing runs rank high and routine reads rank low; take the top 10 as suspects, not causes."
- Display name: unchanged ("Rank agent actions by spectrum-based fault localization")
- Path: direct statement edit with History at the theme closeout.

## recovered-errors-count-as-failure (technique; no direct record)
- Conflict: its statement counts every recovered error as failure; improving-the-harness/1 (per the preread limits) does not treat recovery during a run as a product failure or a bad process.
- Current (32 words): "In a successful run, check a window around each action for an error state it introduced that was later recovered; count that occurrence as failure coverage, so recovered mistakes are not exonerated."
- Draft (32 words): "In a successful run, check a window around each action for an error state it introduced that was later recovered; count it as failure coverage for localization, not as a product failure."
- Display name: unchanged ("Count an error later recovered as failure coverage")
- Path: direct statement edit with History at the theme closeout.

## flaky-suite-runs-fail-together (finding; no direct record)
- Conflict: its statement reads co-failure as a shared cause one fix could cover; improving-the-harness/1 treats co-occurring failures as clues, not proof.
- Current (32 words): "On average 5.4% of suite runs had a flaky failure; in 21% to 57% of suites with several flaky tests, those tests failed together, suggesting a shared cause one fix could cover."
- Draft (39 words): "On average 5.4% of suite runs had a flaky failure; in 21% to 57% of suites with several flaky tests, those tests failed together, a co-failure that may point to a shared cause worth investigating, not proof of one."
- Display name: unchanged ("Several flaky tests in a suite often failed in the same run")
- Path: direct statement edit with History at the theme closeout.

## framework-flakiness-floors (finding; no direct record)
- Conflict: its statement says a test at its framework's floor is fixed only by fixing the framework; the source gives no thresholds, and a matching rate alone establishes neither the cause nor the only fix, so improving-the-harness/1 treats it as a hypothesis to investigate.
- Current (38 words): "Flakiness floors, read from the simplest test in each framework, were under 1% for unit-test frameworks and reached 10% for some end-to-end ones; a test whose score meets its framework's floor is fixed only by fixing the framework."
- Draft (39 words): "Flakiness floors, read from the simplest test in each framework, were under 1% for unit-test frameworks and reached 10% for some end-to-end ones; a test at its framework's floor suggests a framework-cause hypothesis worth investigating, not an established cause."
- Display name: unchanged ("Test frameworks set their own flakiness floor")
- Path: direct statement edit with History at the theme closeout.

## flake-record-keeps-error-code (technique; no direct record)
- Conflict: its statement routes shared-cause flakes to a shared helper fix instead of a per-test retry; improving-the-harness/1 keeps a shared repair for a truly shared cause without making it the only option.
- Current (40 words): "Make each flake record keep the error code and the operation from the first failing line, so flakes sharing one cause, such as file-lock errors on rename or remove, point at a shared helper fix instead of a per-test retry."
- Draft (38 words): "Keep each flake record's error code and operation from the first failing line, so flakes sharing one cause, such as file-lock errors on rename or remove, can point to a shared helper fix rather than a per-test retry."
- Display name: unchanged ("Keep the error code and operation of the first failing line in each flake record")
- Path: direct statement edit with History at the theme closeout.

## ignore-stdin-at-the-launcher (technique; no direct record)
- Conflict: its statement applies stdin 'ignore' or a written and closed pipe to every child and asserts that grandchildren inherit a non-pipe and that the CLI otherwise hangs; the example has specific preconditions (no-input children; the source records no harness hang), and improving-the-harness/1 does not make a shared-site change universal.
- Current (40 words): "Spawn each child from the shared runner or launcher with stdin 'ignore', or write and close the pipe, so every grandchild inherits a non-pipe; an agent CLI that reads piped stdin to end of input otherwise hangs on any OS."
- Draft (38 words): "Spawn no-input children from the shared runner or launcher with stdin 'ignore'; for a child that needs input, supply it, then close its pipe. Check what descendants read: one agent CLI reads piped stdin until end of input."
- Display name: "Give no-input child processes stdin 'ignore' at the shared launcher" (slug kept; current "Give child processes stdin 'ignore' at the shared launcher")
- Path: direct statement edit with History at the theme closeout.

## close-the-production-loop: Notes annotation (queued, not applied)
- Conflict: its Notes restate the 2026-11-19 policy as current (capture only from records, never from someone remembering to tag; the loop failing silently until automatic capture exists), and its first implementation line lists automatic-only capture and the one-or-two-occurrence rule. The original owner source stays untouched.
- Constraint: the body is 249 words against the 250 cap, so an extra Notes line does not fit. With the draft statement and the replacement below the body is 249 words.
- Queued replacement of the capture note (the one change to Notes), at the closeout:
  - Current: "Capture comes from records, such as the sign-off database, reverts in version control and the person's corrections in sessions, never from someone remembering to tag a failure."
  - After: "Historical, 2026-11-19 policy (capture and thresholds now under improving-the-harness/1; this and the not-built note do not override it): capture from records, never from someone remembering to tag a failure."
- Queued History line with it: "2026-11-27 improving-the-harness closeout: Notes marked historical per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-idea-rewordings-2026-11-27.md): the capture and occurrence notes, the not-built note and the owner-decision implementation line record the 2026-11-19 owner policy; improving-the-harness/1 replaces its automatic-only capture and one-or-two-occurrence entry rule for ordinary changes and keeps the level A or B containment response; the notes do not override it. The capture note's examples (sign-off database, version-control reverts, session corrections) were cut to fit the body cap and remain in the owner source. The level B shadow and anomaly-reporting notes are not revised (improving-the-harness/7)."
- Kept verbatim: the failure-signals note, the implementation lines, the level B shadow note (improving-the-harness/7's subject, not revised by /1), the anomaly-reporting note and the not-built note (covered by the replacement's marker).

## Checked and left unchanged (bounded observations or optional techniques)
- failures-repeat-across-sessions, edit-site-and-repeat-runs-ablation, localized-skill-edits-fewer-regressions, single-sample-reflection-worst-cell, requested-tool-table-raised-pass-rate, per-site-findings-rediscovered-class, rule-lists-in-three-places-drifted: findings stated as observations with their settings; the Why bounds them (association, single study, single seed, comment-based figures).
- walk-action-to-skill-lines, mine-fix-on-fix-hotspots, root-cause-without-location-sweep, flag-diverged-clone-sibling, one-finding-per-class-with-sibling-sites, read-only-tool-builder-on-request, explicit-inherited-handle-list, gateway-runs-tool-loop, resolve-temp-root-once: techniques describing one implementation, optional under the decision; the read-only builder is an example within existing authority, not a grant of broader access.

## Summary table
| Slug | Kind | Record | Current words | Draft words | Display name after |
|---|---|---|---|---|---|
| close-the-production-loop | process | no direct record | 39 | 37 | Capture real-use signals reliably; contain one credible irreversible or compounding failure at once and weigh the rest by consequence |
| grow-the-harness-from-agent-asks | process | no direct record | 40 | 37 | Grow the agent's verification harness from its asks, judged by need |
| fix-the-class-at-a-shared-point | principle | signed (agreed 2026-11-17) | 36 | 38 | Fix a shared cause once, where its cases pass through |
| localize-the-edit-site | process | signed (agreed 2026-11-17) | 38 | 40 | unchanged |
| fix-where-replicates-diverge | technique | no direct record | 27 | 35 | Inspect where replicate runs diverge |
| action-spectrum-fault-localization | technique | no direct record | 38 | 37 | unchanged |
| recovered-errors-count-as-failure | technique | no direct record | 32 | 32 | unchanged |
| flaky-suite-runs-fail-together | finding | no direct record | 32 | 39 | unchanged |
| framework-flakiness-floors | finding | no direct record | 38 | 39 | unchanged |
| flake-record-keeps-error-code | technique | no direct record | 40 | 38 | unchanged |
| ignore-stdin-at-the-launcher | technique | no direct record | 40 | 38 | Give no-input child processes stdin 'ignore' at the shared launcher |

## Decision text and bundle impacts at the closeout
- Item-based: decision:evaluation/8's bundle holds measure-oversight-in-deployment, whose relation reason is queued; refresh it at the closeout. The other changed items are in no agreed decision bundle (improving-the-harness/1 is not yet recorded).
- Citation-only text refreshes (policy unchanged, all item revisions current): the improving-the-harness/1 title substitution changed the decision text of agent-memory/7, verification/6 and evaluation/1, so their recorded bundles no longer match their text; re-record each with its existing statement and a fresh bundle at the closeout. No live refresh now. context-engineering/9's Open note does not change its revision.
- Overlaps with earlier queues: evaluation-1, evaluation-8, verification-2, verification-6 and verification-10 queues name these items; all were applied at their theme closeouts, and every "before" value here is the current post-closeout text, so nothing conflicts.

## JSON (drafts)
```json
[
 {
  "slug": "close-the-production-loop",
  "draft": "Capture real-use signals reliably, from existing records and attributed reports, automating where that helps. One credible irreversible or compounding failure starts containment and investigation or a bounded trial; weigh other signals by consequence, recurrence, benefit and cost.",
  "display_name": "Capture real-use signals reliably; contain one credible irreversible or compounding failure at once and weigh the rest by consequence"
 },
 {
  "slug": "grow-the-harness-from-agent-asks",
  "draft": "Grow the harness an agent checks its work with (tools, context, rules) from real needs: ask the agent what it lacked, checking what already exists, then build, adapt, defer or decline each request by need and value.",
  "display_name": "Grow the agent's verification harness from its asks, judged by need"
 },
 {
  "slug": "fix-the-class-at-a-shared-point",
  "draft": "When cases truly share a cause, a repair at a shared point they pass through, such as a common helper or runner, can fix them once. Similar symptoms are clues, not proof; local or coordinated fixes remain valid.",
  "display_name": "Fix a shared cause once, where its cases pass through"
 },
 {
  "slug": "localize-the-edit-site",
  "draft": "Before editing a skill or prompt, locate the part behind a failure where feasible; contrasting failing and passing runs is one aid. Prefer the smallest coherent edit, broader when justified, since whole-run rewrites can fix one task and break others.",
  "display_name": null
 },
 {
  "slug": "fix-where-replicates-diverge",
  "draft": "Where replicate runs diverge, the harness may leave a decision to chance, making that point a candidate to inspect. Divergence does not prove a defect, and runs that all act alike can still be wrong.",
  "display_name": "Inspect where replicate runs diverge"
 },
 {
  "slug": "action-spectrum-fault-localization",
  "draft": "Treat actions as statements and runs as tests; score each action with Ochiai, so actions common in and specific to failing runs rank high and routine reads rank low; take the top 10 as suspects, not causes.",
  "display_name": null
 },
 {
  "slug": "recovered-errors-count-as-failure",
  "draft": "In a successful run, check a window around each action for an error state it introduced that was later recovered; count it as failure coverage for localization, not as a product failure.",
  "display_name": null
 },
 {
  "slug": "flaky-suite-runs-fail-together",
  "draft": "On average 5.4% of suite runs had a flaky failure; in 21% to 57% of suites with several flaky tests, those tests failed together, a co-failure that may point to a shared cause worth investigating, not proof of one.",
  "display_name": null
 },
 {
  "slug": "framework-flakiness-floors",
  "draft": "Flakiness floors, read from the simplest test in each framework, were under 1% for unit-test frameworks and reached 10% for some end-to-end ones; a test at its framework's floor suggests a framework-cause hypothesis worth investigating, not an established cause.",
  "display_name": null
 },
 {
  "slug": "flake-record-keeps-error-code",
  "draft": "Keep each flake record's error code and operation from the first failing line, so flakes sharing one cause, such as file-lock errors on rename or remove, can point to a shared helper fix rather than a per-test retry.",
  "display_name": null
 },
 {
  "slug": "ignore-stdin-at-the-launcher",
  "draft": "Spawn no-input children from the shared runner or launcher with stdin 'ignore'; for a child that needs input, supply it, then close its pipe. Check what descendants read: one agent CLI reads piped stdin until end of input.",
  "display_name": "Give no-input child processes stdin 'ignore' at the shared launcher"
 }
]
```

## Closeout queue (reviewer-accepted 2026-11-27 at 14c2dbbc; review/codex-review/improving-the-harness-1-audit-2026-11-27.md)
- Accepted as unapplied candidates for the improving-the-harness theme closeout only: the 11 drafts above, with their display names, the 11 typed metadata entries in review/improving-the-harness-1-metadata-2026-11-27.json, and the historical Notes replacement for close-the-production-loop with its History line.
- Signed, via ./sb propose and owner acceptance (2): fix-the-class-at-a-shared-point, localize-the-edit-site. Direct edits with History (9): close-the-production-loop, grow-the-harness-from-agent-asks, fix-where-replicates-diverge, action-spectrum-fault-localization, recovered-errors-count-as-failure, flaky-suite-runs-fail-together, framework-flakiness-floors, flake-record-keeps-error-code, ignore-stdin-at-the-launcher.
- Bundle refreshes (4): evaluation/8 (holds measure-oversight-in-deployment, whose relation reason is queued); citation-only text refreshes, policies unchanged, of agent-memory/7, verification/6 and evaluation/1. No live write now.
