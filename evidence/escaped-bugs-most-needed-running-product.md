---
name: Escaped bugs most often needed the running product to catch
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence+}
---
Of 29 bugs one team let escape over 90 days, the cheapest check that would have caught each was the running product for 10, integration tests for 6, unit tests for 5, replay for 2 and none for 6.

## Sources
- notes/items/heal-dev-benchmark.md: one company's 90 days
- notes/items/heal-dev-verification-harness.md: the same 29 escapes happened despite about 4,300 unit tests; most sat between the agent and the backend

## History
- 2026-11-16 b48: created from Heal's PR-reviewer benchmark
- 2026-11-16 b48: Sources line added from Heal's verification-harness post
