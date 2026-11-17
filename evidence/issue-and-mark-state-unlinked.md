---
name: Tracking issues stayed open after their flaky marks were gone
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
Two tracking issues stayed open with no flaky marks left, because issue state and mark state were not linked.

## Sources
- notes/items/gh-nodejs-node-pull-65562.md: issues 54534 and 63212

## History
- 2026-11-16 b46: created from Node PR 65562
