---
name: Grader fixes moved scores but barely the ranking
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: mixed}
---
Under a stricter preservation contract, the median score moved by -2.14 percentage points while the rank correlation with the old ranking was 0.9974.

## Sources
- notes/items/neurips-cc-virtual-2026-172887.md: one benchmark's sensitivity check; abstract only

## History
- 2026-11-16 b24: created from Red-Teaming the Grader
- 2026-11-18 f-assess: also evidence- on check-a-setting-by-its-effect (assessment item 6): fixing a scorer that ignored a declared field moved absolute scores but left the ranking nearly unchanged (0.9974), so the inert setting barely changed the ranking decision
- 2026-11-18 x: attached both for and against check-a-setting-by-its-effect; now one mixed attachment (owner ruling: mixed type)
