---
name: Prune unused tools only when the prompt cache is idle
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Move a tool unused over 10 prompts across 2+ sessions, or over 5 sessions, into the agent's deny settings, and apply the change only after 60 idle minutes so the prompt cache is not broken mid-use.

## Sources
- notes/items/gh-microsoft-tokeneconomizer.md: toolprune/ and plugin/denylist.py; no effect where only four tools load

## History
- 2026-11-16 b53: created from the TokenEconomizer repo
