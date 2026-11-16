---
name: Compare paths by text first, then by no-follow file identity
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Compare two paths by text first and, only on a mismatch, by a no-follow file-identity check (lstat), rewriting neither path.

## Sources
- notes/items/gh-pytest-dev-pytest-issues-11895.md: samefile_nofollow in pytest's collection; the fallback cost one repo 44,377 lstat calls, and a workaround took collection from 22.4 s to 11.8 s (issue open)

## History
- 2026-11-16 b38: created from pytest issue 11895 and its follow-ups
