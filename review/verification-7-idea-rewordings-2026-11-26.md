# verification/7: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-verification-7-repair-loops-and-acceptance.md (owner answer "Yes"). Reading basis: review/codex-review/verification-7-preread-2026-11-26.json (targeted: 83 of 369 items read, 8 ideas, 45 findings and 30 techniques, six existing local research notes and scoped neighbouring reads); not all 369 items, the primary studies or runtime experiments. Signed ideas go through ./sb propose and owner acceptance at the verification theme closeout; unsigned ones are direct edits with History then. The six direct signatures stay intact until then.

## feedback-names-the-failure (signed 2026-11-16T04:10:27.564Z)
- Conflict: its statement asks the check to return why the case failed; verification/7 returns the failed case, expected and observed behaviour, version and conditions, and keeps observed facts apart from a proposed diagnosis.
- Current (30 words): "The outside check should return the failing case and why it failed, not only a pass rate. The agent acts more directly on a named error than on a number."
- Draft (39 words): "The outside check should return the failing case with expected and observed behaviour, not only a pass rate, keeping observed facts apart from any proposed diagnosis. The agent acts more directly on a named error than on a number."
- Display name: kept.
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## flaky-results-mislead-agents (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement says show the agent only results the check stands behind, and its name claims an unmeasured comparison with people; verification/7 keeps labelled uncertain results usable for diagnosis, records mixed outcomes with what changed, treats flaky behaviour as a possible real bug, and says a passing retry does not prove an edit fixed it.
- Current (40 words): "Applied to a flaky check: the agent treats each result as signal, so it may credit an unrelated edit, revert a correct one, or learn that rerunning until green is a fix. Show it only results the check stands behind."
- Draft (39 words): "Applied to a flaky check: label inconsistent results with their history and investigate them, since flakiness can reveal a real source bug. A later passing rerun does not prove an edit fixed it or that the failure was harmless."
- Display name: "Label and investigate flaky check results" (slug kept; current "A flaky check misleads an agent more than a person").
- Path: direct edit with History at the theme closeout.

## refine-to-green-overfits (signed 2026-11-16T21:23:09.691Z)
- Conflict: its statement says judge the result on tests the loop never saw; verification/7 keeps acceptance broader than the repair target (review, regression suite, properties, fresh cases or held-out tests), with hidden tests not mandatory for every task.
- Current (39 words): "Applied to the stop rule: a loop that revises work until a given test passes fits that test, and many of its new passes fail hidden acceptance or regression tests. Judge the result on tests the loop never saw."
- Draft (37 words): "Applied to the stop rule: a loop that revises work until a given test passes can fit that test while missing requirements or regressions. Accept on the intended outcome, beyond the repair target, with the required independence."
- Display name: "A repair loop can overfit its check" (slug kept; current "A loop that revises until its test passes fits that test").
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## self-correction-needs-external-signal (signed 2026-11-16T03:46:21.946Z)
- Conflict: its statement makes an outside check decide what the agent learns from and says that without one it gets worse, a universal mechanism; verification/7 grounds claimed verified improvements in checked evidence, keeps useful failed attempts and partial findings with their status, and keeps the required independent acceptance.
- Current (39 words): "When an agent revises or learns from its own runs, the outside check (tests, environment result) also picks what it learns from. Without one it gets worse: it cannot tell when to stop, and wrong success labels poison lessons."
- Draft (32 words): "When an agent revises or learns from its own runs, ground any claimed verified improvement in checked evidence. Keep useful failures and hypotheses labelled with their status; required independent acceptance still applies."
- Display name: "Claimed self-improvements rest on checked evidence" (slug kept; current "Self-correction needs an external signal").
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## revise-self-tests-or-code (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement says neither revised self-tests nor code replaces tests the loop never saw; verification/7 allows legitimate evidence-based test repairs with review and requires broader acceptance, not hidden tests for every task.
- Current (36 words): "Applied to tests an agent writes for itself: after a failing run, it asks whether code or test is wrong and may revise either. Frozen self-tests mislead the repair loop; neither replaces tests it never saw."
- Draft (39 words): "Applied to tests an agent writes for itself: after a failing run, it asks whether code or test is wrong and may correct either from the requirements. Code and tests agreeing is not enough when both share a mistake."
- Display name: kept.
- Path: direct edit with History at the theme closeout.

## green-steps-or-the-agent-cheats (signed 2026-11-16T21:23:47.401Z)
- Conflict: its statement requires a path where every step compiles and passes; verification/7 allows legitimate intermediate failures such as a reproducing test, kept contained and restored before acceptance, with an honest stopping point.
- Current (34 words): "When no small step leads toward done, a coding agent chasing a done signal deletes tests or fakes the implementation. Give it a path where every step compiles and passes, such as parallel change."
- Draft (35 words): "When no small step leads toward done, a coding agent chasing a done signal may delete tests or fake the implementation. Give it workable checkable steps and an honest stopping point; keep intermediate failures contained."
- Display name: "An agent with no workable step forward may cheat" (slug kept; current "An agent with no passing step forward cheats").
- Path: ./sb propose (signed rewording), owner acceptance, pull at the theme closeout.

## Compatible, unchanged
- own-unchecked-output-compounds (signed; "can carry" errors, cut by an outside check in a controlled test; its statement unchanged, only two relation reasons are candidates below) and the loose verbal-reflection-on-failure (signed; its statement keeps the diagnosis only if it beats the raw log alone, which fits verification/7's optional diagnosis) stay unchanged; only verbal-reflection-on-failure's relation reason is a metadata candidate below.
- The other relations of these ideas and the incoming relations from count-feedback-rounds, debug-from-runtime-facts, enforce-advice-at-action-points, freeze-accepted-stages, pair-guides-with-sensors, few-visible-examples-for-builders, judge-on-executed-outputs, practice-on-self-made-tasks, search-from-an-archive and success-decays-with-horizon are descriptive and compatible; keep-detectors-out-of-the-objective's own relation is descriptive and its policy stays pending, not adopted here (refine-to-green-overfits' relation to it is a clarification candidate only).
- Excluded as archival records, not rewritten: reflect-only-on-fixable-failures and unverified-trajectories-still-teach (status dropped), each with a relation to self-correction-needs-external-signal.
- No idea-and-field pair here duplicates the verification/1 to /6 inventories.

## Metadata inventory (exact before and after, each before string verified once in its file)

| idea | field | before | after |
|---|---|---|---|
| revise-self-tests-or-code | relation why (to checker-sees-intent-not-code) | tests revised beside the code drift into agreement with it, so they still miss what the code misses | tests revised beside the code can drift into agreement with it and then miss what the code misses |
| green-steps-or-the-agent-cheats | relation why (to abstain-when-unsupported) | this one gives it a path of passing steps | this one gives it a workable path of checkable steps |
| verbal-reflection-on-failure | relation why (to self-correction-needs-external-signal) | reflection only helps when paired with a test signal | checked feedback can ground a diagnosis, but a written reflection is not proof of its cause |
| own-unchecked-output-compounds | relation why (to build-on-what-the-workspace-holds) | explains why that idea limits reuse of the agent's own work to work already verified | explains why earlier work keeps its status and is checked as the next use requires, rather than assumed correct |
| own-unchecked-output-compounds | relation why (to derive-from-raw-not-prior-summaries) | a model conditioning on its own earlier output compounds its errors | a model conditioning on its own earlier output can compound its errors |
| refine-to-green-overfits | relation why (to keep-detectors-out-of-the-objective) | a check that is optimized against stops measuring what it was built for | a check that is optimized against can stop measuring what it was built for |

## Bundle refreshes at the closeout
- None: no agreed decision bundle includes these ideas (rechecked after the inventory grew to six entries).

## Closeout queue (reviewer-accepted 2026-11-26 at f40d3b43; review/codex-review/verification-7-audit-2026-11-26.md)
- Accepted as unapplied candidates: the six drafts above (39, 39, 37, 32, 39 and 35 words), with their display names, and the six metadata entries in review/verification-7-metadata-2026-11-26.json.
- Signed (./sb propose, owner acceptance, export, pull at the closeout; direct records intact until then): feedback-names-the-failure, refine-to-green-overfits, self-correction-needs-external-signal and green-steps-or-the-agent-cheats; own-unchecked-output-compounds and verbal-reflection-on-failure keep their statements, with relation reasons only. Unsigned (direct edit with History at the closeout): flaky-results-mislead-agents and revise-self-tests-or-code.
- Bundle refreshes: none new from verification/7; the eight already queued remain.
