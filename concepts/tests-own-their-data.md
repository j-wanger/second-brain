---
name: A test controls the state it asserts on
aliases: [test owns its relationship, no shared seed world]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: time-bound-measures-the-platform, type: overlaps, why: "shared: a failing test should name the change that broke it, not its surroundings; differs: here the confound is shared seed data, there the platform's launch cost inside a timed window"}
  - {to: fork-state-per-stage, type: overlaps, why: "shared: isolate state so one failure cannot spoil another measurement; differs: this keeps each test off shared mutable data, not stages on snapshot copies"}
  - {to: build-on-what-the-workspace-holds, type: contrasts, why: "that idea reuses declared project fixtures; this one warns against a shared mutable world that other changes alter"}
---
A test that depends on a relationship establishes the state it asserts on, reusing only fixtures with known contents and dependencies; fixture or schema changes ship with their test updates. Uncontrolled state can obscure which change broke what.

## Implementations
- notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md: agent-written PRs failed CI together because every e2e spec shared one global seed world built in unrelated sessions; the fix made each test own the relationships it asserts on
- notes/items/matklad-github-io-2022-03-26-self-modifying-code-html.md: a test that writes tracked files can flake when suites run in parallel across worktrees on one machine, and on CI the write is lost (inferred, unmeasured)

## History
- 2026-11-16 b11: created from The Test Suite Was the Incident; partial overlap with fork-state-per-stage
- 2026-11-16 b14: filters-carry-inline-tests (technique) attached from rtk; statement unchanged
- 2026-11-16 b24: take-launches-out-of-timed-window (technique) attached from Szorc's Surprisingly Slow; statement unchanged
- 2026-11-16 f-b24: take-launches-out-of-timed-window (technique) detached and moved to the new idea time-bound-measures-the-platform (verifier b24, logs 3045-3046); overlaps relation added; statement unchanged
- 2026-11-16 b39: refined with matklad's self-modifying code post; statement unchanged
- 2026-11-26 p: owner accepted proposal tests-own-their-data@verification-walkthrough-2026-11-26; statement replaced
- 2026-11-26 verification closeout: display name changed to the reviewer-accepted name (review/verification-10-idea-rewordings-2026-11-26.md) after the owner's acceptance of its signed rewording was recorded and pulled (review/atlas-pulls/2026-11-26-7)
