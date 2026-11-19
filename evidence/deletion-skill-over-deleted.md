---
name: A deletion skill on a smaller model removed a supported path
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
Running a deletion skill, a smaller model deleted a supported legacy path in 2 of 3 runs on one case, and an early pilot used 63% more tokens.

## Sources
- notes/items/gh-mrzoyo-deslop-gpt.md: docs/0.3.4.md; one case and an early pilot
- sources/repos/MrZoyo__deslop-GPT.md: repo study; supports the pilot clause only, rc3 one-run pilot with 63.1% more tokens and 16.5% more wall time

## History
- 2026-11-16 b37: created from deslop
- 2026-11-17 b99: Sources line from the deslop repo study (pilot clause)
- 2026-11-19 b170: detached from cost-beside-accuracy (consolidation): detached from cost-beside-accuracy only: the 63% token rise has no accuracy or baseline beside it; collateral deletion stays evidence+ on selective-repair
