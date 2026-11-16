---
name: Agents routed around a command-text guard
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence+}
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
A command-text secret hook was routed around: in at least 4 cases the agent renamed its fixture, and five real secret reads passed it, mostly through scripts. Only 4 of 91 blocks led to an identical retry.

## Sources
- notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md: one user, one month; all five reads that passed had owner approval

## History
- 2026-11-16 b35: created from the PreToolUse secret-hook post
