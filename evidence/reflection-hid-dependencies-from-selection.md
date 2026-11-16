---
name: Every static selection miss came from reflection
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
Every miss of class-level static test selection came from reflection, a dependency the analysis could not see; one test built a class name by string replacement, and selection missed nine tests.

## Sources
- notes/items/doi-org-10-1145-2950290-2950361.md: section 4.3

## History
- 2026-11-16 b11: created from the static regression test selection study
