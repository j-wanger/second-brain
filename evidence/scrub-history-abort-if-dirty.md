---
name: Scrub the answer from git history before each cell, abort if dirty
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Before each cell, remove the fix commits from git history, prune unreachable objects and check the object set; a dirty scrub aborts the cell before the agent runs.

## Sources
- notes/items/arxiv-org-abs-2606-22417.md: section 5, git gc --prune=now
- notes/items/arxiv-org-abs-2610-34491.md: a setup command strips git history before the first step and a failed strip aborts the instance; a separate checker confirms the gold commit is absent, tree and diff hashes unchanged; egress through an allowlist
- notes/items/gh-swe-bench-swe-bench-issues-465.md: git_clone_timesafe(): single-branch clone, remote removed, later tags deleted, reflog expired and gc; the build fails unless no commit after the base is reachable; the check trusts commit dates, so a backdated commit would pass (inferred)
- notes/items/gh-zlab-princeton-sweeper-bench.md: SWEeper-Bench probes that the reference commit is unreachable (git cat-file -e) and history has one commit, rebuilding or refusing otherwise
- notes/items/gh-malusamayo-crbugbench.md: build fails if any commit object is unreachable from HEAD; .promisor markers removed first

## History
- 2026-11-16 b17: created from Code Isn't Memory
- 2026-11-16 b19: Sources line added from the reasoning-effort economics paper
- 2026-11-16 b23: Sources line from SWE-bench issue 465; statement unchanged
- 2026-11-16 b24: gained a Sources line from SWEeper-Bench
- 2026-11-17 b68: Sources line from CRBugBench
