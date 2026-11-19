---
name: Adding tests to the prompt mostly helped but sometimes broke a correct answer
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: mixed}
---
Adding tests to the prompt one at a time mostly raised correctness, but sometimes an added test turned a correct answer wrong, which the authors attribute to lost in the middle.

## Sources
- notes/items/arxiv-org-abs-2402-13521.md: section 5.2; no counts for the reversals

## History
- 2026-11-16 b49: created from TGen
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
