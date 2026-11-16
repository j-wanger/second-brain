---
name: Log CLI calls through a PATH shim for a valid-first-call rate
kind: technique
attached_to:
  - {to: count-feedback-rounds, as: technique}
---
Put a PATH shim in front of a CLI that logs each call the agent makes as lookup, invalid or action, and report the share of tasks whose first call was valid.

## Sources
- notes/items/gh-nicobailon-skill-diet.md: scripts/observe.mjs

## History
- 2026-11-16 b37: created from skill-diet
