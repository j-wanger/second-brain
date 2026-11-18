---
name: Disable every installed plugin when building an eval workspace
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Keep eval sessions apart from the operator's own setup by listing every installed plugin when the workspace is built and disabling each one, since an absent entry means enabled and a hand-kept denylist goes stale.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: agent_eval/tools/hermetic.py

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
