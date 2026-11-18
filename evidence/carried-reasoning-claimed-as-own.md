---
name: Reasoning carried in a user message is claimed as the model's own
kind: finding
attached_to:
  - {to: keep-own-reasoning-in-turn-history, as: evidence+}
---
Prior reasoning sent in an assistant turn taught one model to emit thinking tags in answers; carried in a user message instead, the model could not tell who wrote it and claimed it as its own when asked.

## Sources
- sources/repos/pydantic__pydantic-ai.md: docs/capabilities/thinking.md; measured on one model, no sample size stated

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
