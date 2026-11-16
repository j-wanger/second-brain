---
name: Compare paths by text first, then by no-follow file identity
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Compare two paths by text first and, only on a mismatch, by no-follow file identity (lstat), rewriting neither. Identity cannot replace one spelling where a path is a key or printed, and fails on some volumes.

## Sources
- notes/items/gh-pytest-dev-pytest-issues-11895.md: samefile_nofollow in pytest's collection; the fallback cost one repo 44,377 lstat calls, and a workaround took collection from 22.4 s to 11.8 s (issue open); samefile returned False on UNC mounts (issue 7678); the note: keys and printed paths need one spelling

## History
- 2026-11-16 b38: created from pytest issue 11895 and its follow-ups
- 2026-11-16 f-b38: stated limits added (verifier b38, missed item): identity does not replace a canonical spelling for keys or printed paths, and identity checks fail the other way on some volumes (samefile False on UNC mounts)
