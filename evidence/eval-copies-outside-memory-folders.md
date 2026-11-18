---
name: "Run each eval arm in a fresh copy outside any folder with agent memory files"
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Before every session, hard-reset each arm's copy to a tagged base, load only project settings, and keep copies outside any folder whose CLAUDE.md or AGENTS.md the harness would load as memory.

## Sources
- sources/repos/clirimajeti__agent-rules-bench.md: bench/run.mjs resets and cleans each copy; an earlier run under a folder with its own CLAUDE.md leaked those instructions into every session

## History
- 2026-11-17 b119: created from the agent-rules-bench repo study
