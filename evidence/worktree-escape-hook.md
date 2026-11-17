---
name: A pre-tool hook denies paths outside the agent's own worktree
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Before every specialist tool call, scan all argument strings and deny any that name a path outside its private worktree, the integrated repository by path or basename, other workspace paths, or a bare cd up.

## Sources
- sources/repos/KaituoZhang__AsynCodeBench.md: core/workspace_isolation.py (unmeasured)

## History
- 2026-11-17 b97: created from the AsynCodeBench repo study
