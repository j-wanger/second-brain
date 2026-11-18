---
name: Park a long-lived agent after consecutive failed turns
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Count a long-lived agent's consecutive failed turns; at the limit (default 3) move it to a failed state that only a manual resume leaves, and reset the count on any successful turn.

## Sources
- sources/repos/jonwiggins__optio.md: docs/persistent-agents.md and reconcile-persistent-agent.ts (unmeasured)

## History
- 2026-11-17 b134: created from the Optio repo study
