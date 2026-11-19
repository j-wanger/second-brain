---
name: "When the prompt is too long, drop the diff and let the agent explore"
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
When a review prompt is too long, retry without the diff and tell the agent to explore the files itself.

## Sources
- notes/items/gh-anthropics-claude-code-security-review.md: claude-code-security-review github_action_audit.py

## History
- 2026-11-16 b62: created, from the claude-code-security-review repo
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): drops the diff part of one review prompt on overflow
