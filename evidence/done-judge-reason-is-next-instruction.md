---
name: A done judge's reason becomes the agent's next instruction
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Have the completion judge return a structured verdict {ok, reason, impossible}; when the condition is unmet, its reason becomes the agent's next instruction, and an impossible verdict ends the goal as failed.

## Sources
- notes/items/code-claude-com-docs-en-goal.md: /goal evaluator; unmeasured

## History
- 2026-11-16 b34: created from the /goal docs
