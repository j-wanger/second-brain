---
name: A large test prune lost coverage an independent review restored
aliases: [test pruning campaign]
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
  - {to: independent-verifier, as: evidence+}
---
One test-pruning campaign removed 48,278 test and support lines (40.7%). An independent review then found nine coverage gaps, which were restored, and three baseline failures turned out to be real delivery bugs.

## Sources
- notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md: one campaign on one subsystem

## History
- 2026-11-16 b8: created from the test-audit skill
