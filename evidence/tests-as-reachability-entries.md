---
name: Treat tests as entry points of a deletion finder
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Make every test file an entry point of the reachability graph a dead-code finder uses, so it never proposes deleting a test. It does not help cuts that judge tests themselves.

## Sources
- notes/items/ona-com-stories-knip-automation.md: proposed from Knip's entry handling, where tests count as entries only for some runners; unmeasured

## History
- 2026-11-16 b40: created from Ona's Knip automation post
