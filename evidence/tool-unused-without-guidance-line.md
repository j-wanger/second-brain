---
name: A navigation tool went mostly unused until a guidance line named it
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: mixed}
---
Two models called a navigation tool in 2 and 1 of 24 runs alone, 13 and 16 with a guidance line, which cut the second's cost per run from $0.136 to $0.074. Elsewhere guidance left it unused (0/12, 0/20).

## Sources
- sources/repos/intel__dokimi.md: docs/preparing-a-repository-evidence.md; one repository, 24 cells per arm

## History
- 2026-11-17 b132: created from the dokimi repository
- 2026-11-18 f-b132: statement gives both models' call counts and ties the cost drop to the second model only; it had joined one model's counts to the other's cost (verifier b132, log 18279)
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
