---
name: In a test generator, the intent summary mattered most and mutant feedback least
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
  - {to: feedback-names-the-failure, as: evidence-}
---
In a test generator's ablation, a short written summary of the method's purpose contributed most to mutation score, test repair second, and listing surviving mutants in the prompt least.

## Sources
- notes/items/arxiv-org-abs-2506-02954.md: MutGen RQ3; ranking from the text, exact numbers only in a figure (unverified)

## History
- 2026-11-16 b50: created from MutGen
