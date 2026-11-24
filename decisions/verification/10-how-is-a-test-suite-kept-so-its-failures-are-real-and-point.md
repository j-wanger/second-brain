---
id: verification/10
theme: verification
question: How is a test suite kept so its failures are real and point to their cause?
principle: 'Keep test failures real and attributable: each test creates the data it asserts on, runs under users'' conditions on every target platform, and flaky tests are fixed by impact.'
check: 'Inspect the suite and CI config for four items: (1) tests asserting on relationships create that data in setup rather than relying on shared seed data; (2) waits poll a condition with a timeout, not fixed sleeps; (3) CI runs on each platform the product ships to, with no warm-up step or environment change users lack unless a test injects the hard condition; (4) a flake list ranked by flips and blocked builds exists, with the top entries ticketed. PASS: all four. PARTIAL: two or three. GAP: one or none, or flakes are handled only by silent retry.'
status: proposed
ideas:
- tests-own-their-data
- fix-the-flaky-head
- test-under-users-conditions
- pass-on-one-platform-not-another
- time-bound-measures-the-platform
- wait-on-the-condition-not-time
- small-shards-localize-failures
loose: []
from:
- verification/13
audit: passes
---
**Default:** Keep test failures real and attributable: each test creates the data it asserts on, runs under users' conditions on every target platform, and flaky tests are fixed by impact. Wait on a condition rather than fixed time, keep process launches out of timed windows, and split large changes into shards so a failure points to its part. Rank flaky tests by how often they flip and how much work they block, and fix the head rather than making CI kinder than users' environments.
**Why:** Agent-written PRs failed CI together because every end-to-end spec shared one seed world built in unrelated sessions, so a failure reported drift, not which change broke what. A kinder test environment, such as a warm cache or a filesystem lacking a failure mode, stops CI seeing failures users still hit.
**Changes when:** Test-run cost dominates: smaller shards cost more runs, and one company skips flaky non-critical tests in CI as a deliberate coverage trade; count escaped failures before adopting either.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
