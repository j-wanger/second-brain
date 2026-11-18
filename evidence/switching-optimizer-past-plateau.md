---
name: A different optimizer usually moved past another's plateau
kind: finding
attached_to:
  - {to: flat-curve-is-not-convergence, as: evidence+}
---
On 10 Frontier-CS problems no optimizer dominated (per-problem wins 3, 3 and 4); a different optimizer seeded from a plateaued candidate usually kept improving, and composing engines beat each alone at a matched $20 budget (63.2 against 55.4).

## Sources
- sources/repos/gepa-ai__gepa.md: omni post; Claude Sonnet 4.6 for all engines; seeds not stated; the plateau-switch evidence is shown for two problems

## History
- 2026-11-17 b127: created from the GEPA repo study
