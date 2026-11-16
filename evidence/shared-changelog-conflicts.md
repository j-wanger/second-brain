---
name: One shared changelog file kept causing merge conflicts
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
A single shared changelog file caused constant merge conflicts between parallel changes; placeholder lines lessened but did not solve them. One file per change, compiled and deleted at release, did.

## Sources
- notes/items/docs-gitlab-com-development-changelog.md: GitLab's 2018 move, from its blog post; no counts given

## History
- 2026-11-16 b35: created from GitLab's changelog docs
