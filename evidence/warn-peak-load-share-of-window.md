---
name: Warn when peak loaded config passes a share of the window
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Count agent configuration tokens in two groups, always loaded (instruction files, hooks) and on demand (skills, commands), and warn when the peak load passes 0.20 of the model's context window.

## Sources
- sources/repos/redhat-community-ai-tools__harness-eval.md: analysis/budget.py and context_utilization.py; the threshold's basis is not given (unmeasured)

## History
- 2026-11-18 b152: created from the harness-eval repo study
