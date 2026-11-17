---
name: When the agent stops early, tell it the time left and continue
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
In a fixed-budget run, when the agent ends a turn early, send a short message stating the remaining time and keep the session going.

## Sources
- notes/items/machinelearning-apple-com-research-harness-autonomous-ml-engineering.md: Appendix B

## History
- 2026-11-16 b61: created from Apple's minimal ML-engineering harness paper
- 2026-11-16 f-b61: moved from pull-status-not-pushed-nudges to enforce-advice-at-action-points, beside send-back-announced-next-step and submit-reminder-with-turn-budget (verifier b61, log 9473): the harness pushes the message on an event; the agent does not pull it
