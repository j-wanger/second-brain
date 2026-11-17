---
name: Diff an agent-edited acceptance list against a frozen copy
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Keep the acceptance list as data where only a status flag may change, and have the harness diff every other field against a frozen copy, instead of a prompt warning not to edit or remove tests.

## Sources
- notes/items/anthropic-com-engineering-effective-harnesses-for-long-running-agents.md: proposed by the note against the harness's prompt-only rule; untested

## History
- 2026-11-16 b49: created from Anthropic's long-running harness post
