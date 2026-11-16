---
name: Build a real-fault set by inverting mined fixes
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Mine bug-fix commits, keep those that compile, reproduce with a test and isolate to a pure fix, and rebuild the faulty version by applying the inverse fix diff to the fixed version.

## Sources
- notes/items/homes-cs-washington-edu-mernst-pubs-mutation-effectiveness-fse2014-abstract-html.md: Just et al., FSE 2014; 357 kept of 1,179 mined commits; the set became Defects4J

## History
- 2026-11-16 b29: created from Just et al., FSE 2014
