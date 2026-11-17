---
name: Put the destructive call inside the guard
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Place a destructive call inside its guard, not after guard || action, where an undefined guard exits nonzero and the action runs unguarded. A self-delete guard matches ids by prefix both ways; a short self id counts as self.

## Sources
- sources/repos/Ark0N__Codeman.md: skills/codeman/SKILL.md and isSelfSession in src/cli-agent.ts (self id under 8 characters counts as self); unmeasured

## History
- 2026-11-17 b88: created from the Codeman repo
