---
name: The best test-time strategy flipped with question difficulty
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
Beam search over process-reward scores won on harder questions and low budgets, best-of-N on easy questions and high budgets. Sequential revisions beat parallel samples at equal budget; harder questions needed a mix.

## Sources
- notes/items/arxiv-org-abs-2408-03314.md: Snell et al., MATH only; PaLM 2-S* was fine-tuned for revision and verification because prompting alone did not produce these skills; on the hardest bin no method helped much

## History
- 2026-11-16 b16: created from Snell et al. on test-time compute
