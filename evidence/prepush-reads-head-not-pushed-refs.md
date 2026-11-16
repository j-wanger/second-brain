---
name: Pre-push hook runners checked HEAD, not the pushed refs
aliases: [lefthook 1612, push-file list from HEAD]
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence-}
  - {to: guard-fails-closed, as: evidence+}
---
A repro failed four cases on one hook runner: pushing a branch not checked out, or a delete-only push, skipped every job and the push went through, because an empty file list silently skips the job.

## Sources
- notes/items/gh-evilmartians-lefthook-issues-1612.md: one reporter's self-contained repro on lefthook 2.2.2, code read at master; issue open, no comments; a second runner had the same class of bug in open issues (working tree content, first ref only)

## History
- 2026-11-16 b9: created from lefthook #1612
