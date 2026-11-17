---
name: Kill every process group found among a child's descendants
kind: technique
attached_to:
  - {to: descendant-holds-the-handle, as: technique}
---
To kill a tree whose grandchildren started their own process group, read the process table, walk the child's descendants and kill every distinct group found. It costs a process listing and races with pid reuse.

## Sources
- notes/items/gh-microsoft-playwright-blob-main-tests-config-commonfixtures-ts.md: Playwright's killProcessGroup on POSIX SIGKILL reads ps or /proc; the note also reads an early return once the leader has exited, so grandchildren left in its group survive (inferred, not run)
- notes/items/gh-nodejs-node-issues-64406.md: a Node maintainer, on the earlier killDeep request: listing pids then killing them races new spawns and pid reuse (unmeasured)

## History
- 2026-11-17 b83: created from the Playwright child-process fixture study
- 2026-11-17 b83: Sources line added from Node issue 64406
