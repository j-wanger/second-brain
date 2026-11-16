---
name: An empty file list nearly made a generator delete everything
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
A changelog generator passed an empty file list to its remove-all step would have deleted everything; the fix guards the empty case.

## Sources
- notes/items/docs-gitlab-com-development-changelog.md: GitLab, 2018; a single incident, no counts

## History
- 2026-11-16 b35: created from GitLab's changelog docs
