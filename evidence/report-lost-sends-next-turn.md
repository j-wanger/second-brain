---
name: Tell the agent at its next turn which of its sends failed
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Report an agent's failed outbound messages at its next turn, ahead of new work: list at most 5 with reference, age, reason and a 60-character excerpt, count the rest, and resend nothing automatically.

## Sources
- sources/repos/enes-alatas__spool.md: maxSendFailuresTold and maxLostExcerpt in prompt.go

## History
- 2026-11-17 b123: created from the spool repo study
