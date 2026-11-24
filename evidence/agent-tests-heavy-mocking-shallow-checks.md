---
name: In tests of LLM agents from 12 Python projects, mocking was common but rarely tailored, and reasoning checks were few and shallow
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
Of 2,572 test methods for LLM-based agents or tools, 34.4% mocked an agent or tool, only 13.4% used custom test doubles tailored to the test's aim, and 8.7% asserted on reasoning behaviour, typically only its presence.

## Sources
- sources/web/arxiv-2608-08413.md: 240 test modules from 12 Python projects on popular frameworks; no separate rate for mocking the LLM itself; counts, not fault-detection measurements; the authors describe simplistic inputs, heavy mocking and shallow validation

## History
- 2026-11-24 b184: created; evidence+ on test-model-output-readers-with-real-shapes: generic fakes and presence-only checks are the weak testing the idea names
