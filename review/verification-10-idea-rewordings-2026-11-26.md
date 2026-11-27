# verification/10: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-verification-10-reliable-diagnosable-tests.md (owner answer "Agreed"). Reading basis: review/codex-review/verification-10-preread-2026-11-26.json (all 92 filed items, 7 ideas, 41 findings and 44 techniques, six existing local research notes and three neighbouring main, frontmatter and relations-only reads); not primary-study reproduction or runtime experiments. Signed ideas go through ./sb propose and owner acceptance at the verification theme closeout; unsigned and READ-recorded ones are direct edits with History then (scripts/propose.py accepts only agreed records).

## tests-own-their-data (signed 2026-11-16T21:22:28.204Z)
- Conflict: its statement has every relationship-dependent test create its own data; verification/10 has each test establish its relevant starting conditions, allows reuse of fixtures, snapshots and helpers with known contents and dependencies and shared immutable data, controls shared mutable state, and requires no blanket recreation.
- Current (40 words): "A test that depends on a relationship creates the data it asserts on, and changes to shared seed data ship with the change that needs them. Otherwise a failure reports that a shared world drifted, not which change broke what."
- Draft (38 words): "A test that depends on a relationship establishes the state it asserts on, reusing only fixtures with known contents and dependencies; fixture or schema changes ship with their test updates. Uncontrolled state can obscure which change broke what."
- Display name: "A test controls the state it asserts on" (slug kept; current "A test creates the data it asserts on").
- Path: ./sb propose (signed rewording), owner acceptance, pull; signature intact until then at the theme closeout.

## fix-the-flaky-head (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement ranks by flips and blocked work and fixes only the head; verification/10 prioritizes by severity, recurrence, exposure, blocked work and investigation cost, rejects a busiest-few-only rule and distinguishes repair from mitigation, quarantine and removal.
- Current (38 words): "Flaky failures concentrate in a few tests. Rank tests by how often they flip and how much work they block, and fix the top ones instead of every flaky test; labelled retries alone may not contain the rest."
- Draft (37 words): "Prioritize flaky tests by severity, recurrence, exposure, blocked work and investigation cost; an infrequent serious defect can outweigh a frequent nuisance. Distinguish repair from mitigation, quarantine and removal, since a passing rerun does not prove a fix."
- Display name: "Prioritize flaky tests by their consequences" (slug kept; current "Rank flaky tests by impact and fix the few at the head").
- Path: direct edit with History at the theme closeout.

## test-under-users-conditions (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement forbids a kinder test environment; verification/10 allows faster machines, warm caches and mocks when the required conditions remain adequately covered elsewhere.
- Current (37 words): "Do not stop flakes by making the test environment kinder than the users' (a warm cache, a filesystem lacking a failure mode): CI then stops seeing failures users still hit. Inject the hard condition in tests instead."
- Draft (35 words): "Cover the user conditions that can affect the promised behaviour. A kinder test environment, such as a warm cache or a filesystem lacking a failure mode, is fine only where those conditions stay covered elsewhere."
- Display name: "Keep users' relevant conditions covered in testing" (slug kept; current "Do not make the test environment kinder than the users'").
- Path: direct edit with History at the theme closeout.

## pass-on-one-platform-not-another (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement says a pass on one platform shows nothing about another and asks to check on each target; verification/10 chooses checks for the environments that can affect the promised behaviour, scopes simulation to its mechanism and requires no full platform matrix on every edit.
- Current (40 words): "A pass on one platform does not show the code works on another: a wrong form can be valid where it was checked and fail only on the target. Check on each target, or make the local platform fail alike."
- Draft (39 words): "A pass on one platform supports only the claim its evidence warrants: a form valid where it was checked can fail on the target. Check relevant targets where their behaviour matters; a simulation tests one mechanism, not the product."
- Display name: "A pass on one platform may not hold on another" (slug kept; current "A pass on one platform says nothing about another").
- Path: direct edit with History at the theme closeout.

## time-bound-measures-the-platform (direct READ record 2026-11-17T00:20:05.277Z, not agreed)
- Conflict: its statement says such a bound measures the operating system and always moves launches out; verification/10 tests a promised startup time, latency or deadline under appropriate conditions, including launch or cold-start cost where relevant.
- Current (34 words): "A test that bounds wall-clock time around process launches measures the operating system, not the code under test. Assert the event instead of elapsed time, or take the launches out of the timed window."
- Draft (40 words): "A wall-clock bound around process launches can measure the platform, not the code. Where launch or cold-start cost is part of a promised startup, latency or deadline, test it under appropriate conditions; elsewhere, asserting the event can isolate the code."
- Display name: "A time bound around process launches can measure the platform, not the code" (slug kept; current "A time bound around process launches measures the platform, not the code").
- Path: direct edit with History; the READ record and its document are preserved exactly, including its override of inherited bundle agreement; no proposal, acceptance question or invented agreement at the theme closeout.

## wait-on-the-condition-not-time (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement asks only for a condition wait; verification/10 adds a bounded deadline with useful failure information and handling of failure or early exit, while a justified intentional delay or corrected timeout stays allowed.
- Current (39 words): "A test that waits on asynchronous work by sleeping or a fixed timeout fails when timing shifts, not when the code breaks. Wait on a condition the work produces; a longer sleep can mask the race, at higher cost."
- Draft (40 words): "A test waiting on asynchronous work waits for the relevant state or completion signal, with a bounded deadline and useful failure output. A fixed sleep alone cannot establish completion, and lengthening it can mask a race; justified delays stay valid."
- Display name: kept.
- Path: direct edit with History at the theme closeout.

## small-shards-localize-failures (signed 2026-11-16T21:22:39.853Z)
- Conflict: its statement splits every large change into shards; verification/10 treats focused tests and dividing changes as aids to locating a problem, notes that passing pieces do not prove their combination, and keeps the assembled outcome checked.
- Current (28 words): "Split a large change into small shards, each tested on its own, so a failure points to the part that caused it. The price is more test runs."
- Draft (37 words): "Focused tests and dividing a change can help a failure point to the part that caused it, at the cost of more runs. Passing parts do not prove their combination, so the assembled result is still checked."
- Display name: "Smaller parts can help a failure point to its cause" (slug kept; current "Small shards make a failure point to its cause").
- Path: ./sb propose (signed rewording), owner acceptance, pull; signature intact until then at the theme closeout.

## Compatible, unchanged
- tests-own-their-data's relations to time-bound-measures-the-platform, fork-state-per-stage and build-on-what-the-workspace-holds (and their reciprocals); time-bound-measures-the-platform's and wait-on-the-condition-not-time's paired relations; pass-on-one-platform-not-another's relation to holdout-matches-the-claim; test-under-users-conditions's relation to open-output-over-multiple-choice; small-shards-localize-failures's relation to fork-state-per-stage and the incoming relation from localize-the-edit-site: descriptive and compatible.
- Already queued once in review/verification-8-metadata-2026-11-26.json, not repeated or overwritten: small-shards-localize-failures's relations to keep-refactors-apart-from-fixes and small-diffs-for-review, and their reciprocals from keep-refactors-apart-from-fixes and small-diffs-for-review; they stay compatible with verification/10.
- Excluded as archival records, not rewritten: flaky-defect-sits-in-the-test, stub-only-what-the-agent-sandbox-lacks, test-memory-on-noisy-input, hosted-runner-layout-not-a-contract and check-new-tests-for-flakiness (status dropped).
- Pending neighbouring policies, including verification/11, are not adopted. No idea-and-field pair here duplicates the verification/1 to /9 or harness-engineering closeout inventories.

## Metadata inventory (exact before and after, each before string verified once in its file)

| idea | field | before | after |
|---|---|---|---|
| test-under-users-conditions | relation why (to time-bound-measures-the-platform) | but a limit users meet on cold starts must still be tested, with injected slowness | but a limit users meet on cold starts must still be tested under appropriate conditions |
| fix-the-flaky-head | relation why (to retry-only-on-the-cause) | this one decides which flaky tests get fixed | this one prioritizes flaky tests by their consequences |
| fix-the-flaky-head | relation why (to fix-the-class-at-a-shared-point) | a ranked list replaces case-by-case flake fixes with one recurring pass over the worst offenders | a consequence-based ranking can group flake fixes at a shared point where that helps, alongside case-by-case fixes |

## Bundle refreshes at the closeout
- None: no agreed decision bundle includes these seven ideas or the ideas whose relation metadata is queued here; the nine refreshes already queued are unchanged.

## Closeout queue (reviewer-accepted 2026-11-26 at 0def9bce; review/codex-review/verification-10-audit-2026-11-26.md)
- Accepted as unapplied candidates: the seven drafts above (38, 37, 35, 39, 40, 40 and 37 words), with their display names, and the three metadata entries in review/verification-10-metadata-2026-11-26.json.
- Signed (./sb propose, owner acceptance, export, pull at the closeout; signatures intact until then): tests-own-their-data and small-shards-localize-failures. Direct edit with History: time-bound-measures-the-platform, its READ record (2026-11-17T00:20:05.277Z) and override preserved exactly, with no proposal or invented agreement; and fix-the-flaky-head, test-under-users-conditions, pass-on-one-platform-not-another and wait-on-the-condition-not-time.
- Bundle refreshes: none new from verification/10; nine queued, unchanged.
