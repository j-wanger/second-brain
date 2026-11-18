---
name: Let a sub-agent definition switch off hooks that do not fit it
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A sub-agent definition lists hooks to disable, such as project-wide tests and self-review for a search agent; at its stop, the hook base finds the running sub-agent type from the last 50 transcript entries and skips those hooks.

## Sources
- sources/repos/carlrannaberg__claudekit.md: src/agents/code-search.md, cli/hooks/subagent-detector.ts and base.ts; unmeasured

## History
- 2026-11-17 b117: created from the claudekit repo study
