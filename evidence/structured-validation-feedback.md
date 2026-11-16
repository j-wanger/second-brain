---
name: "Return validation failures as a structured error list, in the tool's own voice"
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Return a validation failure to the model as the structured error list (JSON, no URLs or context) tagged with its cause, as the tool's own result or a harness-voice feedback part, never as a made-up user turn.

## Sources
- notes/items/gh-pydantic-pydantic-ai.md: output validation loop in one agent framework; whether the shape helps is unmeasured

## History
- 2026-11-16 b14: created from Pydantic AI
