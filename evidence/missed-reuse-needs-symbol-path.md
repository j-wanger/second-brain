---
name: Flag a copied helper only with the existing symbol's path as evidence
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
---
A missed-reuse rule flags an agent edit that copies an existing helper instead of reusing it, and requires a concrete existing symbol path as evidence for each finding.

## Sources
- notes/items/gh-zhen-bo-smell-check.md: the experimental code.missed-reuse rule (unmeasured)

## History
- 2026-11-16 b57: created from smell-check
