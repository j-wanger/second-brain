---
name: Test frameworks set their own flakiness floor
kind: finding
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: evidence+}
---
Flakiness floors, read from the simplest test in each framework, were under 1% for unit-test frameworks and reached 10% for some end-to-end ones; a test whose score meets its framework's floor is fixed only by fixing the framework.

## Sources
- notes/items/engineering-fb-com-2020-12-10-developer-tools-probabilistic-flakiness.md: Meta's probabilistic flakiness score; no thresholds given

## History
- 2026-11-17 b71: created from Meta's flakiness post
