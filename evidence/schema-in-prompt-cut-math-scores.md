---
name: Adding a schema to a JSON instruction cut math scores for some models
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
---
Adding a schema to "reply in JSON" on GSM8K dropped one model from 86.99 to 23.44 (std 22.9 across prompt wordings) and another from 74.70 to 49.25; a third barely moved.

## Sources
- notes/items/arxiv-org-abs-2408-02442.md: Table 1; model dependent, with large variance across wordings

## History
- 2026-11-16 b32: created from "Let Me Speak Freely?"
