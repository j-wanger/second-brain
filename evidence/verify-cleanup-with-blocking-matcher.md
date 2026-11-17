---
name: Judge a cleanup with the same matcher that blocks
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
After a cleanup such as a history rewrite, judge the result with the matcher that blocks the leak, not the cleanup tool's own: case-sensitive literal replacements miss case variants the blocking scanner catches.

## Sources
- notes/items/gh-newren-git-filter-repo.md: the note's remediation runbook (unmeasured)

## History
- 2026-11-16 b46: created from git-filter-repo
