---
name: An unprivileged grading worker resisted all 21 catalogued cheats on one task
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On one task, a verifier running the submission as an unprivileged worker resisted all 21 catalogued cheats; a survey found 22 tasks already carrying their own privilege drop, some still running assertions beside the submission.

## Sources
- sources/repos/harbor-framework__harbor.md: RFC 0003, citing terminal-bench PRs 2114 and 2097; one task, one cheat set; vectors left open include submissions needing root, services under other users and artifact transfer

## History
- 2026-11-17 b130: created from the Harbor repo study
