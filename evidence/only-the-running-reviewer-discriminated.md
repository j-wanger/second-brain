---
name: Only the reviewer that ran the patch told failing from passing
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Every model reviewer seated in one search before the last accepted nearly every patch, failing or not; only the final reviewer, which applied the patch to a scratch copy with git, separated failing from passing patches.

## Sources
- notes/items/arxiv-org-abs-2606-26294.md: Red Queen Gödel Machine App. E.4 and Tab. 15; one search run

## History
- 2026-11-16 b17: created from the Red Queen Gödel Machine
