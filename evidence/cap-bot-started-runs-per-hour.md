---
name: Cap automation runs that bot messages can start
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Let bot-authored messages start autonomous runs only for allowlisted bots, at most 10 runs of one automation per hour, so a run that makes another bot post cannot restart the automation in a loop.

## Sources
- sources/repos/open-inspect__background-agents.md: docs/AUTOMATIONS.md; later bot messages in the hour are skipped and only the first skip is recorded (unmeasured)

## History
- 2026-11-18 b146: created from the Open-Inspect repo study
