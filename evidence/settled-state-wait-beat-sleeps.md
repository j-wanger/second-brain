---
name: Waiting on the settled page state beat fixed sleeps for flaky web tests
kind: finding
attached_to:
  - {to: wait-on-the-condition-not-time, as: mixed}
---
A 2-second sleep after each command cost 2.4x to 4.5x suite time. Waits on the observed settled DOM state fixed 120 of 122 flaky tests at 16% per-file overhead; a 2-second sleep fixed 122 at 784%, a 1-second one 118.

## Sources
- notes/items/arxiv-org-abs-2402-09745.md: WEFix (WWW 2024); flaky set made by deleting developers' own waits, fixed means 10 green reruns; the two misses were state inside third-party libraries that never reaches the DOM

## History
- 2026-11-17 b78: created from WEFix
- 2026-11-17 f-b78: also attached as evidence- to wait-on-the-condition-not-time (verifier b78, logs 11962, 11963): the 2-second sleep fixed 122 of 122, more than the condition wait, at far higher cost
- 2026-11-18 x: attached both for and against wait-on-the-condition-not-time; now one mixed attachment (owner ruling: mixed type)
