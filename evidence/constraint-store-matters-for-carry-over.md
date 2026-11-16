---
name: Removing a constraint store broke only carried-over constraints
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Under matched denominators, removing the session constraint store kept 60 of 60 just-stated checks but violated 10 of 55 carry-over checks (95% CI 0.00 to 0.55).

## Sources
- notes/items/neurips-cc-virtual-2026-172912.md: ten scenarios; one scenario carried the effect, 5 of 5 runs

## History
- 2026-11-16 b12: created from the persistent constraint compliance audit
