---
name: Deliver a non-blocking reminder into the model's context at the tool call
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
For a non-blocking ruling, return the reminder as context added to the model at the matching tool call, not as a message shown only to the user.

## Sources
- notes/items/gh-anthropics-claude-plugins-official.md: the note's proposal, using PreToolUse additionalContext per the hooks docs
- notes/items/gh-anthropics-claude-plugins-official-tree-main-plugins-hookify.md: the note argues for one-line refusal reasons that restate the ruling at the matching tool call, not more start-of-session text (unmeasured)

## History
- 2026-11-16 b44: created from the hookify plugin in Anthropic's official plugin directory; advice delivered at the action where the agent reads it
- 2026-11-16 b66: Sources line added from the hookify repo study
