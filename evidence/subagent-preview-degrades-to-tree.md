---
name: Over budget, a subagent's memory preview shrinks to a file tree, then a notice
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cap a reflection subagent's startup context (about 16_000 estimated tokens); over budget, shrink the parent-memory preview to its file tree, then to a notice telling the worker to read files directly.

## Sources
- sources/repos/letta-ai__letta-code.md: src/agent/subagents/context-budget.ts, 4 characters per token (unmeasured)

## History
- 2026-11-18 b138: created from the Letta Code repo study
