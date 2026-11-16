---
name: Compare suites that differ by exactly one test
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To judge what a single test adds, compare paired suites that differ by exactly that test, and separate the pairs where it adds no coverage; those pairs control for coverage naturally.

## Sources
- notes/items/homes-cs-washington-edu-mernst-pubs-mutation-effectiveness-fse2014-abstract-html.md: Just et al., FSE 2014; of 480 pairs, 258 had no coverage gain

## History
- 2026-11-16 b29: created from Just et al., FSE 2014
