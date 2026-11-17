---
name: Code picks the edit sites, the model fills them
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Choose mutation sites by code from the syntax tree (conditions, loop heads, call callee, receiver and arguments); prompt with the file, the site replaced by a placeholder, and ask for three behaviour-changing one-line replacements, each explained.

## Sources
- notes/items/arxiv-org-abs-2404-09952.md: LLMorpheus PromptSpecGenerator.ts and template-full.hb; the full template beat every ablation (no explanation, no instructions, one mutation)
- notes/items/gh-neu-se-llmorpheus.md: repo PromptSpecGenerator.ts; the model only fills a given hole
- notes/items/arxiv-org-abs-2310-02407.md: BugFarm asks for 3 buggy versions per call at the chosen statements, with parse tags around each; hardness rose only modestly

## History
- 2026-11-16 b25: created from LLMorpheus
- 2026-11-16 b28: Sources line added, from the LLMorpheus repo
- 2026-11-17 b69: attached BugFarm
