---
name: Keep recurring records out of committed files; build the report on read
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Keep a recurring record, such as flakes or session entries, in CI data or commit metadata and build the report when someone reads it. Never append it to a committed file.

## Sources
- notes/items/docs-gitlab-com-development-changelog.md: the note's application of GitLab's move from a shared file to per-change records (unmeasured)

## History
- 2026-11-16 b35: created from GitLab's changelog docs
