---
name: Naming the refactoring type and narrowing the scope raised what models found
kind: finding
attached_to:
  - {to: give-the-located-target, as: evidence+}
---
Of 180 known refactoring opportunities, a generic prompt found 28 (GPT) and 7 (Gemini); naming the type raised this to 94 and 38, a subcategory hint raised GPT to 120, and limiting the search to the target method to 156.

## Sources
- notes/items/arxiv-org-abs-2411-04444.md: hints and scope come from the known answer, so 156 is not unaided; 2024 models, Java, within-file

## History
- 2026-11-16 b64: created from Liu et al.'s LLM refactoring study
