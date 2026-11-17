---
name: A solo agent failed a game build that a harness with a separate evaluator finished
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Building a retro game maker: a solo agent run cost $9 and the game did not work; a planner-generator-evaluator harness cost $200 over 6 hours and the game worked. One run each, and the harness also added a planner.

## Sources
- notes/items/anthropic-com-engineering-effective-harnesses-for-long-running-agents.md: reported from the follow-up post; one run per condition
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: 20 min solo, play mode did not respond to input; one run per condition

## History
- 2026-11-16 b49: created from Anthropic's long-running harness post
- 2026-11-16 b49: Sources line from Anthropic's harness-design post; statement unchanged
