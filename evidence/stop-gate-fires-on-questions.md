---
name: Stop checks fired when the agent paused to ask
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
---
A stop-time check pack fired when the agent stopped to ask the user a question, and an open-todos check pushed an interactive command past its approval steps. A stop gate that cannot tell done from paused overrides asking.

## Sources
- notes/items/gh-carlrannaberg-claudekit.md: two user-filed issues, no counts; the fix was a per-session disable switch

## History
- 2026-11-16 b14: created from claudekit
