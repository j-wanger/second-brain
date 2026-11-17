---
name: Fit ability and difficulty to the agent-by-task pass grid
aliases: [Rasch model]
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Fit a Rasch model, P(success) = sigmoid(ability - difficulty), to the agent-by-task pass grid to get one difficulty per task and one ability per agent.

## Sources
- notes/items/arxiv-org-abs-2604-00594.md: paper 2.1.2, fitted by stochastic variational inference with hierarchical priors; the note estimates about 30 lines with scipy for a small grid

## History
- 2026-11-17 b76: created from the agentic-benchmark IRT paper
