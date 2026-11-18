---
name: Purge later commits from a task's cloned repository
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
After cloning a task repository and checking out the task commit, remove the remote, remote refs, tags and leftover branches, expire the reflog and prune, so later commits are gone from the object database, not merely unreferenced.

## Sources
- sources/repos/cooperbench__CooperBench.md: CHANGELOG.md; checkout only detaches HEAD, so git log --all could show the upstream fix; verified with git cat-file -e; no incident count
- sources/repos/eth-sri__agentbench.md: task setup removes remotes, moves branch refs to commits before the base commit's time, deletes later tags, then expires the reflog and prunes

## History
- 2026-11-17 b120: created from the CooperBench repo study
- 2026-11-17 b123: Sources line from the agentbench repo study
