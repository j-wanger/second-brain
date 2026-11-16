---
name: A test that exposes a real fault often kills no extra mutant
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence-}
---
With coverage held fixed, adding the one test that exposes a real fault killed only about 2 extra mutants on average, and 40% of such tests killed no extra mutant, so a mutant panel can miss a real gain.

## Sources
- notes/items/homes-cs-washington-edu-mernst-pubs-mutation-effectiveness-fse2014-abstract-html.md: Just et al., FSE 2014, paired developer suites differing by one test

## History
- 2026-11-16 b29: created from Just et al., FSE 2014
