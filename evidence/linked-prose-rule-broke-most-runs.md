---
name: A design rule in a linked instructions file broke in most runs
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: mixed}
---
Over 124 sessions, a rule in a linked instructions file broke in Sonnet 8 of 8 and Haiku 5 of 8 runs; lint rule plus folder pointer broke none, about 22% cheaper. Always-loaded prose held, 0 of 12.

## Sources
- sources/repos/clirimajeti__codemyrules.md: one module, two rules, 8-12 runs per setup with a wide spread, idealised review; the always-loaded arm limits the idea: prose the agent loads was followed

## History
- 2026-11-17 b119: created from the codemyrules repo study
- 2026-11-18 x: attached both for and against enforce-advice-at-action-points; now one mixed attachment (owner ruling: mixed type)
