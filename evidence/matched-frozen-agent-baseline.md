---
name: Compare a self-improving agent with a matched frozen agent
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Compare a self-improving agent with a frozen agent given the same observations, tools, budget and repair opportunities, and report update budget, selection cost, tokens and tool use, so memory quality is separated from added search or compute.

## Sources
- notes/items/arxiv-org-abs-2608-03392.md: sections 4.1 and 8.2; proposed protocol, not run
- sources/repos/theseus-labs-rsi__SelfImprove-Bench.md: the initial baseline is a fresh, untrained instance of the same method on identical holdouts, and the CLI refuses to load an evolved workspace as it (unmeasured)

## History
- 2026-11-16 b30: created from the self-evolving coding agents survey
- 2026-11-18 b159: Sources line from the SelfImprove-Bench repo study; statement unchanged
