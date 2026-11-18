---
name: Deny reads on every home sibling outside the allowed paths
kind: technique
attached_to:
  - {to: check-a-setting-by-its-effect, as: technique}
---
When a deny pattern on the home folder cannot express exceptions, and a `~` pattern never matched because `~` is not expanded, walk each ancestor of the allowed paths and deny Read on every child not leading to one.

## Sources
- sources/repos/cyrusagents__cyrus.md: home-directory-restrictions.ts; the CLAUDE.md note says Read(~/**) never matches as a disallowed-tools pattern (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
