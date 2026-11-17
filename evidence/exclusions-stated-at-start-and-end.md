---
name: State the exclusion list at the start and the end of the prompt
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
In a review prompt, state the exclusion lists twice, at the start and again at the end (unmeasured).

## Sources
- notes/items/gh-anthropics-claude-code-security-review.md: claude-code-security-review prompts.py

## History
- 2026-11-16 b62: created, from the claude-code-security-review repo
- 2026-11-16 f-b62: moved from enforce-advice-at-action-points to memory-timing-schedule, beside reinject-rules-by-context-depth (verifier b62, log 9554): stating a list twice in one prompt is advice held in context, not a check at the moment of action
