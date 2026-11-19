---
name: Letting a model warning clear a regex deny traded attacks for less over-blocking
kind: finding
attached_to:
  - {to: judgment-only-narrows-the-guard, as: mixed}
---
On 1,332 labelled tool calls, letting a model check's warning clear a regex deny cut real work blocked from 13.9% to 8.7%, while attacks blocked fell from 134 to 132 of 234; live misses later forced a partial revert.

## Sources
- sources/repos/FailproofAI__failproofai.md: one labelled corpus with 70.8% label agreement; the shipped rule differs from the measured one and has not been re-measured

## History
- 2026-11-17 b93: created from the failproofai repo study
- 2026-11-18 x: attached both for and against judgment-only-narrows-the-guard; now one mixed attachment (owner ruling: mixed type)
