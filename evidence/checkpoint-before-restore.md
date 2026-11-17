---
name: Save a checkpoint before restoring one
status: dropped
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Before restoring a worktree checkpoint, which resets the branch and cleans files, first save a before-restore checkpoint, so the restore itself can be undone.

## Sources
- notes/items/gh-prateekmedia-pi-hooks.md: pi-hooks' checkpoint restore (read in code); restore runs reset --hard on the current branch, which the note flags as a risk after a branch switch

## History
- 2026-11-16 b46: created from pi-hooks
- 2026-11-16 f-b46: dropped (verifier b46, log 6742): snapshotting first makes a restore undoable, not a check out of the actor's reach; the instance is now an Implementations line on the new idea snapshot-before-destructive-action, which states it
