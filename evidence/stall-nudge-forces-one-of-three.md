---
name: A stall nudge restates the check and forces one of three moves
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When a worker gives no receipt past the idle limit, re-run the done check, tell it the result, and make it pick one within 5 minutes: a different decomposition, a verified external blocker reported as STUCK, or STUCK and exit.

## Sources
- sources/repos/asheshgoplani__agent-deck.md: the manager's nudge prompt; a STUCK receipt escalates to the user and stops the worker; unmeasured

## History
- 2026-11-17 b115: created from the agent-deck repo study
