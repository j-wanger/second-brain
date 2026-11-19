---
name: Disclosing limits in tool text cut agent overclaims
kind: finding
attached_to:
  - {to: tool-output-states-its-limits, as: mixed}
---
Over 120 answers per family, overclaims fell from warped to disclosed tool text: scope 120/120 to 9/120, completeness 74/120 to 0/120, uncertainty 120/120 to 24/120, provenance 120/120 to 113/120.

## Sources
- notes/items/arxiv-org-abs-2610-32110.md: Sec. 4; single-shot, no tool loop, adversarially chosen cases: a stress test, not a base rate; the disclosed text also carried instructions

## History
- 2026-11-16 b19: created from the formatter-overclaim paper
- 2026-11-16 f-b19: also attached as evidence- to tool-output-states-its-limits (verifier b19, log 2207: provenance overclaims barely moved, 120/120 to 113/120, so disclosing an ID's namespace did not stop them)
- 2026-11-18 x: attached both for and against tool-output-states-its-limits; now one mixed attachment (owner ruling: mixed type)
