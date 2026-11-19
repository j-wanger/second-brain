---
name: Deny reads on every home sibling outside the allowed paths
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
  - {to: permission-rules-match-the-harm, as: technique}
---
When a deny pattern on the home folder cannot express exceptions, and a `~` pattern never matched because `~` is not expanded, walk each ancestor of the allowed paths and deny Read on every child not leading to one.

## Sources
- sources/repos/cyrusagents__cyrus.md: home-directory-restrictions.ts; the CLAUDE.md note says Read(~/**) never matches as a disallowed-tools pattern (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
- 2026-11-17 f-b121: verifier b121 (log 16843): moved from check-a-setting-by-its-effect to fixed-boundary-over-approvals; enumerating sibling denies carries out a filesystem read boundary
- 2026-11-19 b168: attached to permission-rules-match-the-harm as technique (promotion pass): a deny pattern that could not express exceptions had to be re-expressed per path
