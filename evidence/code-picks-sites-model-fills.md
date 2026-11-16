---
name: Code picks the edit sites, the model fills them
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Choose mutation sites by code from the syntax tree (conditions, loop heads, call callee, receiver and arguments); prompt with the file, the site replaced by a placeholder, and ask for three behaviour-changing one-line replacements, each explained.

## Sources
- notes/items/arxiv-org-abs-2404-09952.md: LLMorpheus PromptSpecGenerator.ts and template-full.hb; the full template beat every ablation (no explanation, no instructions, one mutation)

## History
- 2026-11-16 b25: created from LLMorpheus
