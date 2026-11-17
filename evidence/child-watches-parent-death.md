---
name: The child side watches for a parent killed outright
kind: technique
attached_to:
  - {to: descendant-holds-the-handle, as: technique}
---
Exit hooks do not run when the parent is killed outright or force-stopped, so they cannot be the only cleanup. A relay between parent and child polling its parent pid every 200 ms catches that case and stops the tree.

## Sources
- notes/items/gh-sindresorhus-execa-blob-main-docs-termination-md.md: execa's parent-exit cleanup is a signal-exit hook its docs say skips SIGKILL; the note contrasts a relay that polls process.ppid (unmeasured)

## History
- 2026-11-17 b83: created from execa's termination docs
