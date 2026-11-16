---
name: Drop unparseable, unchanged and duplicate model mutants by code
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Parse each model-proposed mutant; drop syntax errors, candidates identical to the original, duplicates, and a mutant whose span and replacement sit inside another's.

## Sources
- notes/items/arxiv-org-abs-2404-09952.md: LLMorpheus MutantGenerator.ts isDuplicate, with @babel/parser

## History
- 2026-11-16 b25: created from LLMorpheus
