---
name: A tracer change silently broke per-test coverage attribution
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Python 3.14's default coverage core credits a line shared by several tests only to the first, so a per-test coverage selector had to force the older C tracer to keep its attribution right.

## Sources
- notes/items/gh-tarpas-pytest-testmon.md: TestmonCollector in testmon/testmon_core.py

## History
- 2026-11-16 b38: created from pytest-testmon
