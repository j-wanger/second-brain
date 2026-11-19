---
name: Most real faults couple to a mutant; about one in six fits none
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: mixed}
---
Of 357 real Java faults, 73% were coupled to at least one mutant, 10% needed a stronger or new operator, and 17% fit no mutant: algorithm rewrites, broken invariants, overflow, specific literals.

## Sources
- notes/items/homes-cs-washington-edu-mernst-pubs-mutation-effectiveness-fse2014-abstract-html.md: Just et al., FSE 2014; conditional and relational operator replacement and statement deletion were most often coupled; large Java programs and tool-made suites

## History
- 2026-11-16 b29: created from Just et al., FSE 2014
- 2026-11-18 x: attached both for and against measure-checker-on-a-panel; now one mixed attachment (owner ruling: mixed type)
