---
name: One fixed approval form; the first answer wins
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Approvals and questions share one fixed form, with Allow and Deny always at the same indexes; the first answer wins, the same answer again returns 200 and a different one 409.

## Sources
- notes/items/gh-omnara-ai-omnara.md: docs/events/interactions.mdx

## History
- 2026-11-16 b37: created from Omnara
