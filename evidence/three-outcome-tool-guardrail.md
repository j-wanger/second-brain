---
name: "A tool-call check can allow, reject with a message, or halt"
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A check on each tool call returns one of three outcomes: allow; reject, where the call is blocked but the model gets a message and the run continues; or halt the run. The soft reject turns a check into feedback.

## Sources
- notes/items/gh-openai-openai-agents-python.md: tool guardrails in one agent SDK; read, not run
- notes/items/arxiv-org-abs-2607-07405.md: pure, read-only, model-free gates run in order before each write; the first rejection returns an error tool message naming the gate and reason

## History
- 2026-11-16 b14: created from the OpenAI Agents SDK
- 2026-11-16 b33: Sources line added from Reason Less, Verify More
