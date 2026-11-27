---
name: A time bound around process launches can measure the platform, not the code
aliases: [launch cost in timed tests, wall-clock bound measures the OS]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: wait-on-the-condition-not-time, type: overlaps, why: "shared: assert the event, not elapsed time; differs: there any wait on asynchronous work, here the platform's launch cost inside a timed window"}
  - {to: tests-own-their-data, type: overlaps, why: "shared: a failing test should name the change that broke it, not its surroundings; differs: there the confound is shared seed data, here the platform's launch cost inside a timed window"}
---
A wall-clock bound around process launches can measure the platform, not the code. Where launch or cold-start cost is part of a promised startup, latency or deadline, test it under appropriate conditions; elsewhere, asserting the event can isolate the code.

## Implementations
- notes/items/gregoryszorc-com-blog-2021-04-06-surprisingly-slow.md: triage each flaky timed test by asking whether its bound measures the code or the operating system; launch costs differ by platform (2021 estimates of 10 to 30 ms per Windows launch, not re-measured) (the note's inference)
- notes/items/gh-actions-runner-images-issues-8755.md: multi-second disk stalls on a CI host are a plausible cause of timing flakes in spawn and timeout tests (inferred from log gaps, unmeasured)
- notes/items/gh-actions-runner-images-issues-14096.md: a 4 to 60 s spread for one cold launch means no fixed timeout margin is safe; warm up instead of widening margins (the note's inference)
- notes/items/gh-reticlehq-reticle.md: a rule never to assert a duration in a test, because it fails only under load, so only in CI (unmeasured)
- notes/items/gh-actions-runner-images-issues-7320.md: slow process start on Windows plausibly explains flakes in tests that spawn or time child processes; fix them by removing wall-clock thresholds, not raising timeouts (inferred)
- notes/items/gh-actions-runner-images-issues-7320.md: keep a per-shard CI time budget report-only, since runner speed swings between days and a hard limit would fail runs for the platform, not the code (unmeasured)
- notes/items/gh-nodejs-node-pull-64698.md: do not copy a retry test's wall-clock lower and upper bounds into tests on loaded CI runners, where timing asserts are a recurring flake source (unmeasured)

## History
- 2026-11-16 f-b24: created from Szorc's Surprisingly Slow (verifier b24, log 3045): no idea covered a timed test measuring the platform, so new under unattributed-results instead of attaching to tests-own-their-data; take-launches-out-of-timed-window (technique) moved here
- 2026-11-16 b35: wait-on-produced-state (technique) attached from OpenClaw's test-writing guide; statement unchanged
- 2026-11-16 b35: refined with the flaky-test survey; async-wait-leads-flake-causes and flake-fixes-add-condition-waits (evidence+) attached; relation from the new child check-new-tests-for-flakiness; statement unchanged
- 2026-11-16 b35: refined with the runner-images C: drive issue; windows-runner-disk-gap (evidence+) attached; statement unchanged
- 2026-11-16 f-b35: flaky-test survey Implementations line removed (verifier b35, log 4809: the condition-wait fix is stored as flake-fixes-add-condition-waits and the run-alone debt clause as isolation-hides-flakes on exceptions-retire-by-check); async-wait-leads-flake-causes moved to the new idea wait-on-the-condition-not-time (log 4795), overlaps relation added on both sides; statement unchanged
- 2026-11-16 b44: refined with runner-images issue 14096; cold-first-launch-spread (evidence+) and warm-up-launch-measures-itself (technique) attached; bounded by test-under-users-conditions; statement unchanged
- 2026-11-16 f-b47: refined with the reticle study (verifier b47, log 6967: the b47 line was logged but never written); statement unchanged
- 2026-11-16 b64: windows-install-15x-slower (evidence+) attached from the actions/cache study; statement unchanged
- 2026-11-16 b64: refined with runner-images issue 7320; cached-go-test-15x-slower-on-windows and windows-runner-speed-swings (evidence+) attached; statement unchanged
- 2026-11-16 b64: refined with runner-images issue 7320 (report-only time budget); statement unchanged
- 2026-11-16 b64: dev-drive-cut-windows-disk-time (evidence+) attached from runner-images issue 7320; statement unchanged
- 2026-11-17 b78: count-launches-and-io-per-test (technique) attached from Node issue 66584; statement unchanged
- 2026-11-17 b78: refined with Node PR 64698; statement unchanged
- 2026-11-17 b101: hook-forks-blew-timeout (evidence+) attached from the planning-with-files repo; statement unchanged
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/10 (sources/owner/2026-11-26-walkthrough-verification-10-reliable-diagnosable-tests.md); reviewer-accepted wording (review/verification-10-idea-rewordings-2026-11-26.md); its direct READ record (state read) is kept unchanged, so a direct edit with no proposal or agreement; display name changed to the reviewer-accepted name
