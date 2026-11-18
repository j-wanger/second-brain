---
name: "Scaffold self-improvement gains on some task types and not others"
kind: finding
attached_to:
  - {to: improve-scaffold-before-weights, as: evidence-}
---
A loop that edits only an agent's scaffold can gain on multi-step coding tasks yet give little on reasoning benchmarks, where the whole system may score below its base model used alone.

## Sources
- notes/items/arxiv-org-abs-2504-15228.md: SICA's agent edits its own Python scaffold over 15 iterations with no weight updates and is scored on coding and reasoning benchmarks alike
- sources/repos/THU-Agent__continual-harness-evolution.md: Meta-Harness onboarding says search fits long-horizon repeated tasks with a fixed model and a stable evaluation loop, and fits poorly when the gain must come from the model (unmeasured)

## History
- 2026-11-18 c: demoted from idea scaffold-self-improvement-varies-by-task: A measured result ("gain on multi-step coding tasks yet give little on reasoning benchmarks") that limits the scaffold lever improve-scaffold-before-weights prefers; it decides no choice itself.
