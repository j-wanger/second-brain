---
name: Adding tests to the prompt mostly helped but sometimes broke a correct answer
kind: finding
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: evidence+}
---
Adding tests to the prompt one at a time mostly raised correctness, but sometimes an added test turned a correct answer wrong, which the authors attribute to lost in the middle.

## Sources
- notes/items/arxiv-org-abs-2402-13521.md: section 5.2; no counts for the reversals

## History
- 2026-11-16 b49: created from TGen
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): content of one part of a single generation prompt, not per-turn standing context; as evidence+, not mixed
