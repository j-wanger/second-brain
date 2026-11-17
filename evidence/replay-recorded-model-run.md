---
name: Replay a recorded model run to test the harness
kind: technique
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: technique}
---
Swap the model client for an adapter that plays back a recorded real run, so harness code is tested against real response shapes at no model cost.

## Sources
- notes/items/heal-dev-benchmark.md: a replay adapter selected by an environment variable plays a recorded model run at zero cost
- notes/items/heal-dev-verification-harness.md: ports and adapters chosen by environment variable, so the same binary runs in production and tests; mocking the model API at the HTTP layer was judged low value

## History
- 2026-11-16 b48: created from Heal's PR-reviewer benchmark
- 2026-11-16 b48: Sources line added from Heal's verification-harness post
