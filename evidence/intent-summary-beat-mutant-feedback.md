---
name: In a test generator, the intent summary mattered most and mutant feedback least
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
In a test generator's ablation, a short written summary of the method's purpose contributed most to mutation score, test repair second, and listing surviving mutants in the prompt least.

## Sources
- notes/items/arxiv-org-abs-2506-02954.md: MutGen RQ3; ranking from the text, exact numbers only in a figure (unverified); the summary is model-written from the code
- conflicts with: survivor-feedback-ablation

## History
- 2026-11-16 b50: created from MutGen
- 2026-11-16 f-b50: evidence- on feedback-names-the-failure removed; Sources line notes the summary is model-written from the code (verifier b50, log 7407)
- 2026-11-16 b55: conflicts-with line added: AdverTest's ablation (b55) found hiding survivors cost 14 points
