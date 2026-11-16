---
type: problem
name: agent-evaluation
aliases: [benchmarking agents, measuring a context element]
---
How to measure whether an agent, or one part of its context, actually helps.

## Concepts
- separate-retrieval-from-use: Score finding separately from using
- planted-ground-truth: Plant known items to score exactly
- ablation-ladder: Add one ingredient at a time to see what each does
- freeze-memory-before-scoring: Keep evaluation data out of what the agent learns or sees
- distractor-probe: Add one irrelevant item and measure the damage
- measure-forward-transfer: Measure whether earlier tasks help later ones
- no-weighted-composite-score: Score per class, not one combined number
- shift-ground-truth-and-retest: Change the ground truth, then retest
