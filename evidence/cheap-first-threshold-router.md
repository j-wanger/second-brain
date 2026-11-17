---
name: Send a task to the first cheap model whose predicted solve chance clears a threshold
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Score each candidate model's chance of solving the task, walk the models from cheapest up, and send the task to the first that clears a threshold; if none does, send it to a fixed anchor model.

## Sources
- sources/repos/TransformerOptimus__superscout.md: code/router/router_spec.json and infer.py; per-model solved and failed embedding centroids plus base rate feed a logistic head; theta 0.3

## History
- 2026-11-17 b107: created from the SuperScout repo study
