---
name: Write the failure each guard compensates for beside it
kind: technique
attached_to:
  - {to: scaffolding-expires-with-the-model, as: technique}
---
Beside each guard, hook or ruling write one line, "compensates for: <failure>, seen <date>"; when the model changes, re-test each mechanism by removing it, so the removal audit is cheap.

## Sources
- notes/items/anthropic-com-engineering-managed-agents.md: proposed by the note author from Anthropic's Managed Agents post; untested

## History
- 2026-11-16 b64: created from Anthropic's Managed Agents post
