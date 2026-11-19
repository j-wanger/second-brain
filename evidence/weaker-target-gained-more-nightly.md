---
name: A weaker target gained more from nightly skill learning
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: mixed}
---
In nightly skill learning on one benchmark, a weaker target gained +11.9 points against +6.0 for a stronger one, with 44 against 20 points of headroom; one seed, and a seed check on the weak target spread −1.9 to +4.7.

## Sources
- sources/repos/microsoft__SkillOpt.md: docs/sleep/RESULTS.md; the gain tracked headroom, not model strength

## History
- 2026-11-18 b141: created from the SkillOpt repo study
- 2026-11-18 f-b141: verifier b141 (log 19201): the recall_k=10 vs 20 result removed from the Sources line; a different single-seed measurement, its 1.4-point difference below the source's 1.5-point noise floor, so not stored
- 2026-11-18 x: attached both for and against select-changes-with-the-deployed-agent; now one mixed attachment (owner ruling: mixed type)
