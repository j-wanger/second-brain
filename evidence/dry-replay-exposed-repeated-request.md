---
name: A dry replay exposed an agent repeating one request 87 times
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
Replaying a recorded real run through the harness, with no model call, showed the agent asking for the same refresh 87 times.

## Sources
- notes/items/heal-dev-verification-harness.md: one observation from Heal's harness; no rate given

## History
- 2026-11-16 b48: created from Heal's verification-harness post
