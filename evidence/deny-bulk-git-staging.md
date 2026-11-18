---
name: Deny bulk git staging with a blocking hook
kind: technique
attached_to:
  - {to: see-the-set-before-a-sweeping-action, as: technique}
---
A pre-tool hook denies bulk staging (git add -A, dot or colon, git commit -a, also inside chains and git -C) by exiting 2, which blocks the call and shows the reason; exit 1 does not block.

## Sources
- sources/repos/tillmeier__claude-code-guardrails.md: hooks/git-staging-guard.sh; called a habit guard, not a sandbox (unmeasured)

## History
- 2026-11-18 b159: created from the claude-code-guardrails repo study
