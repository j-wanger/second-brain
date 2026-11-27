---
name: Keep users' relevant conditions covered in testing
aliases: [CI kinder than production, environment fix hides a failure class]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: time-bound-measures-the-platform, type: bounds, why: "taking launches out of a timed window suits code under test, but a limit users meet on cold starts must still be tested under appropriate conditions"}
  - {to: open-output-over-multiple-choice, type: supports, why: "both score under the conditions of real use"}
---
Cover the user conditions that can affect the promised behaviour. A kinder test environment, such as a warm cache or a filesystem lacking a failure mode, is fine only where those conditions stay covered elsewhere.

## Implementations
- notes/items/gh-actions-runner-images-issues-14096.md: tests of time limits users meet on a cold first launch should inject slowness, not depend on a warm runner, so a warm-up step does not hide those limits (unmeasured)
- notes/items/gh-actions-runner-images-issues-14096.md: moving CI work onto a filesystem without 8.3 short names would hide a recurring short-path failure class that users on the default filesystem still hit (the case to avoid, unmeasured)
- notes/items/gh-testing-library-dom-testing-library.md: a single dispatched event is not a user action; a real click fires a chain (pointerdown, mousedown, focus, mouseup, click), so a test should name which links it skips (unmeasured)
- notes/items/docs-datadoghq-com-tests-flaky-tests-early-flake-detection.md: flake-detection repeats inside one process can miss a flake, since leaked state or warm caches hide it; run each repeat in a fresh process (the note's inference, unmeasured)
- notes/items/gh-actions-runner-images-issues-7320.md: the slow drive's temp path uses the Windows short-name form, which caught a real bug class; moving temp to a faster drive would hide it in CI, so if it moves, keep one test pinning the short path
- notes/items/gh-focus-trap-focus-trap.md: under jsdom, which lacks layout and native Tab movement, many focus-trap mutants would be invisible; the note would grade in a real browser instead, at higher cost and flakiness (unmeasured)
- notes/items/gh-astral-sh-uv-blob-main-github-workflows-setup-dev-drive-ps1.md: TEMP on the fast drive hides a real short-path failure (avoid)

## History
- 2026-11-16 b44: created from runner-images issue 14096; no idea covered environment fixes that hide a failure class from CI
- 2026-11-16 b44: fast-leg-reproduces-slow-leg-class (technique) attached from Agent of Empires; statement unchanged
- 2026-11-16 f-b44: unsourced remedy 'fix the code' removed from the statement (verifier b44, log 6402)
- 2026-11-16 b57: refined with DOM Testing Library; statement unchanged
- 2026-11-16 b63: refined with Datadog's Early Flake Detection docs; statement unchanged
- 2026-11-16 b64: refined with runner-images issue 7320; statement unchanged
- 2026-11-17 f-b70: refined with focus-trap (verifier b70, log 10871), moved from keep-only-observable-planted-bugs; statement unchanged
- 2026-11-17 b77: refined with uv's setup-dev-drive script; statement unchanged
- 2026-11-17 f-b102: sample-one-noise-type-per-dialogue (technique) attached, moved from planted-ground-truth (verifier b102, log 14676); statement unchanged
- 2026-11-17 f-fix-b103: sample-one-noise-type-per-dialogue detached; the f-b102 attachment above was judged wrong (verifier fix-b103, logs 15279 and 15281); statement unchanged
- 2026-11-18 c: test-memory-on-noisy-input demoted to technique test-memory-on-noisy-input, attached here ('Test a memory system on dialogues with realistic user noise' carries out 'Do not make the test environment kinder than the users' ... Inject the hard condition in tests' for memory tests; one source (PERMA).)
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/10 (sources/owner/2026-11-26-walkthrough-verification-10-reliable-diagnosable-tests.md); reviewer-accepted wording (review/verification-10-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/10 (review/verification-10-metadata-2026-11-26.json): relation why (to time-bound-measures-the-platform)
