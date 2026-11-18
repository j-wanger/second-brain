---
name: A model picks the majority solution from all candidate diffs
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
Show a model every candidate diff for a task in one prompt, ask it to judge which candidates are the same solution and pick one from the majority, returning its index in tags that code parses.

## Sources
- sources/repos/augmentcode__augment-swebench-agent.md: the ensembler prompt and parser; the prompt mentions candidate explanations the code never supplies; no ablation against a single rollout

## History
- 2026-11-17 b115: created from the Augment SWE-bench agent repo study
