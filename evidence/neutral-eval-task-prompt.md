---
name: "Eval prompts describe the task only, never the behaviour under test"
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Give every arm a prompt that describes only the task. Telling the agent to follow the project's conventions sends every arm to the docs and hides the difference being measured.

## Sources
- sources/repos/clirimajeti__agent-rules-bench.md: study design rules, with fresh copies of the same kind for every arm (unmeasured)

## History
- 2026-11-17 b119: created from the agent-rules-bench repo study
