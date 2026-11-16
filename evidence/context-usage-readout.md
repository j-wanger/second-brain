---
name: Append a context-usage readout to every tool result
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
Append a line to every tool result giving tokens used against the limit, with an over-limit warning to compact now, so the model knows when to manage its context.

## Sources
- notes/items/arxiv-org-abs-2609-37725.md: the prompt also teaches that an edit forces re-reading everything after it, so batch edits

## History
- 2026-11-16 b30: created from Context Language Models
