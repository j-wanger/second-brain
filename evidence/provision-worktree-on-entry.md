---
name: Hooks provision the agent's checkout before it works
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
A session-start hook installs runtimes and dependencies, and a directory-change hook provisions a checkout only when it has none installed, such as a fresh worktree, so agent worktrees start runnable without the agent setting them up.

## Sources
- sources/repos/renovatebot__renovate.md: sessionstart-check.ts, cwdchanged-check.ts and utils/provision.ts; a missing runtime manager is skipped with a message (unmeasured)

## History
- 2026-11-18 b152: created from the Renovate repo study
