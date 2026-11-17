---
name: Deliver a non-blocking reminder into the model's context at the tool call
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
For a non-blocking ruling, return the reminder as context added to the model at the matching tool call, not as a message shown only to the user.

## Sources
- notes/items/gh-anthropics-claude-plugins-official.md: the note's proposal, using PreToolUse additionalContext per the hooks docs

## History
- 2026-11-16 b44: created from the hookify plugin in Anthropic's official plugin directory; advice delivered at the action where the agent reads it
- 2026-11-16 b66: Sources line added from the hookify repo study
- 2026-11-17 f-b66: hookify Sources line removed (verifier b66, log 10171): the note argues about blocking refusal reasons, not a non-blocking ruling returned as context; 10170 already covers it on enforce-advice-at-action-points
