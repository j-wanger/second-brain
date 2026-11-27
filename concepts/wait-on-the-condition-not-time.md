---
name: A test waits on the state the work produces, not on time
aliases: [condition waits, async-wait flakes, sleep-based tests]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: time-bound-measures-the-platform, type: overlaps, why: "shared: assert the event, not elapsed time; differs: there the timed window holds process launches, here any wait on asynchronous work"}
---
A test waiting on asynchronous work waits for the relevant state or completion signal, with a bounded deadline and useful failure output. A fixed sleep alone cannot establish completion, and lengthening it can mask a race; justified delays stay valid.

## Implementations
- notes/items/uber-com-blog-flaky-tests-overhaul.md: from the 2021 post: reproduce a flaky test alone and under CPU stress, repeated, on the failing OS, before and after the fix; a static check bans timed waits in tests
- bound: notes/items/gh-testing-library-dom-testing-library.md: a polling wait on a condition with a default timeout can still hide timing bugs, so a grader needs deterministic timing rather than a condition wait (the note's opinion, unmeasured)
- bound: notes/items/gh-microsoft-playwright.md: auto-retrying assertions belong only where the system under test is truly asynchronous; in synchronous code retrying hides real ordering bugs (unmeasured)
- bound: notes/items/gh-chromedevtools-chrome-devtools-mcp.md: a quiet-window settle rule says nothing changed lately, not that the action caused what changed; late timers and slow fetches slip past it (the note's caution, unmeasured)
- notes/items/cs-gmu-edu-winglam-publications-2020-lametal20issre-pdf.md: a 'speed up tests' commit removed a sleep and made tests flakier; a flake green on rerun can hide a real race (the case to avoid, inferred)
- notes/items/arxiv-org-abs-2402-09745.md: a wait helper returns false on timeout instead of throwing, so a wait that never resolves passes silently into the assertion (the case to avoid)
- sources/repos/Ark0N__Codeman.md: a turn's end is confirmed by silence lasting the 75th percentile of the last 20 idle-detection durations plus 20%, clamped to bounds (a tuned time wait; the case to avoid, unmeasured)
- notes/items/doi-org-10-1145-3476105.md: the note author, reading the flaky-test survey, advises condition waits over longer bounds or more reruns (unmeasured; the survey's cause shares and repairs are attached as findings)
- +5 more like these: notes/items/arxiv-org-abs-2603-25226.md; notes/items/gh-anthropics-claude-code-issues-92264.md; notes/items/gh-e2b-dev-e2b.md; notes/items/gh-nodejs-node-pull-63361.md; notes/items/arxiv-org-abs-2103-02669.md
- notes/items/arxiv-org-abs-2603-25226.md: web test agents mistook transient rendering delays and async updates for failures, tied to rarely using the wait tool; the prompt called any deviation a FAIL with no waiting rule (authors' trace reading, unmeasured)
- notes/items/gh-anthropics-claude-code-issues-92264.md: raising the stall timeout hides the symptom and disables real stall detection (unmeasured)
- notes/items/gh-e2b-dev-e2b.md: sandbox start gated on a ready command, not a delay (unmeasured)
- notes/items/gh-nodejs-node-pull-63361.md: a deflake swapped interval and sleep for a listener on a line the fixture already prints; validated locally only
- notes/items/arxiv-org-abs-2103-02669.md: the paper says adding or increasing a delay lowers the chance of failure without fixing the cause (unmeasured)

## History
- 2026-11-16 f-b35: created (verifier b35, log 4795): no idea covered tests that wait on time instead of the produced state; time-bound-measures-the-platform holds only process launches; async-wait-leads-flake-causes moved here
- 2026-11-16 f-fix-b39: sleep clause stated as the source does and the Implementations line attributed to the note author (verifier fix-b39, log 6033); flake-fixes-add-condition-waits (evidence+) attached
- 2026-11-16 b43: refined with Lam et al. 2020; flaky-root-causes-timing-and-shared-state attached; statement unchanged
- 2026-11-16 m-b43: History blocks from two lanes joined after the union merge; the other lane's line moved back up to its section
- 2026-11-16 b48: refined with Uber's flaky-tests overhaul post; statement unchanged
- 2026-11-16 f-b43: guessed sub-agent timeout line moved here from fan-out-only-for-separable-work (verifier b43, log 6187); statement unchanged
- 2026-11-16 f-fix-b47: 2610-10263 sub-agent timeout line removed (verifier fix-b47, log 7541): out of the idea's scope; statement unchanged
- 2026-11-16 b55: refined, Implementations line from WebTestBench
- 2026-11-16 b57: bound from DOM Testing Library; statement unchanged
- 2026-11-16 b65: refined with the Claude Code idle-session park issue; statement unchanged
- 2026-11-16 b68: refined with E2B; statement unchanged
- 2026-11-17 b68: refined with Node PR 63361; statement unchanged
- 2026-11-17 f-b65: Claude Code issue 92264 line removed (verifier b65, log 10166): an agent watchdog's stall threshold is liveness detection, not a test waiting on async work; statement unchanged
- 2026-11-17 b75: refined with Playwright; tool-side-retry-with-typed-reasons and controlled-clock-at-boundary attached; statement unchanged
- 2026-11-17 b76: refined with the UI flaky tests study; statement unchanged
- 2026-11-17 b78: child-holds-lock-prints-ready (technique) attached from Node PR 64698; statement unchanged
- 2026-11-17 b78: refined with WEFix; settled-state-wait-beat-sleeps and most-web-commands-flaky-prone (evidence+) attached; statement unchanged
- 2026-11-17 b79: act-then-settle-compact-outcome (technique) attached and a bound line added from chrome-devtools-mcp; statement unchanged
- 2026-11-17 f-b78: statement reworded (verifier b78, logs 11962, 11963): settled-state-wait-beat-sleeps (evidence-) shows a longer sleep can be the most reliable fix, only far costlier
- 2026-11-17 f-b78: verifier b78 (log 11967): WEFix swallowed-timeout line moved to guard-fails-closed; a wait that cannot confirm its condition and passes is a fail-open guard; statement unchanged
- 2026-11-17 b83: output-or-exit-readiness-wait (technique) attached from the Playwright child-process fixture study; statement unchanged
- 2026-11-17 b88: refined with the Codeman repo; register-waiter-before-send (technique) attached; statement unchanged
- 2026-11-17 f-b88: verifier b88 (log 13224): Codeman percentile silence-wait line marked the case to avoid; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/10 (sources/owner/2026-11-26-walkthrough-verification-10-reliable-diagnosable-tests.md); reviewer-accepted wording (review/verification-10-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
