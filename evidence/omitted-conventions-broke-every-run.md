---
name: Omitting the conventions made every run break one and cost more
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
In a 40-convention study, runs given no conventions all broke one and cost 35% more (+21% to +50%) than runs given them as 1.9k tokens of short always-loaded prose or as lint rules.

## Sources
- sources/repos/clirimajeti__agent-rules-bench.md: README summary of the confirmatory 40-rules study, 96 runs, one project (bulletproof-react)

## History
- 2026-11-17 f-b119: created from a miss found by verifier b119 (the measured omission arm was stored nowhere); evidence- because loaded content here paid for itself; the signed-off statement asserts only that loaded content costs tokens every turn, which this does not dispute
