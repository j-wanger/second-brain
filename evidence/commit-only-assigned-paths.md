---
name: Commit only the files under an agent's assigned paths
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
When the harness commits a specialist agent's worktree, it stages only files under the agent's assigned paths and logs the rest as ignored, so out-of-scope edits never enter integration.

## Sources
- sources/repos/KaituoZhang__AsynCodeBench.md: core/manager.py (unmeasured)

## History
- 2026-11-17 b97: created from the AsynCodeBench repo study
