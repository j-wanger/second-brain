---
name: A time bound around process launches measures the platform, not the code
aliases: [launch cost in timed tests, wall-clock bound measures the OS]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: tests-own-their-data, type: overlaps, why: "shared: a failing test should name the change that broke it, not its surroundings; differs: there the confound is shared seed data, here the platform's launch cost inside a timed window"}
---
A test that bounds wall-clock time around process launches measures the operating system, not the code under test. Assert the event instead of elapsed time, or take the launches out of the timed window.

## Implementations
- notes/items/gregoryszorc-com-blog-2021-04-06-surprisingly-slow.md: triage each flaky timed test by asking whether its bound measures the code or the operating system; launch costs differ by platform (2021 estimates of 10 to 30 ms per Windows launch, not re-measured) (the note's inference)

## History
- 2026-11-16 f-b24: created from Szorc's Surprisingly Slow (verifier b24, log 3045): no idea covered a timed test measuring the platform, so new under unattributed-results instead of attaching to tests-own-their-data; take-launches-out-of-timed-window (technique) moved here
