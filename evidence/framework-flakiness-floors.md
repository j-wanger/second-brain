---
name: Test frameworks set their own flakiness floor
kind: finding
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: evidence+}
---
Flakiness floors, read from the simplest test in each framework, were under 1% for unit-test frameworks and reached 10% for some end-to-end ones; a test at its framework's floor suggests a framework-cause hypothesis worth investigating, not an established cause.

## Sources
- notes/items/engineering-fb-com-2020-12-10-developer-tools-probabilistic-flakiness.md: Meta's probabilistic flakiness score; no thresholds given

## History
- 2026-11-17 b71: created from Meta's flakiness post
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
