---
name: A leak scan covers every surface where text lives in a repo
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
A leak or identity scan reads every surface where text lives in version control: blob contents, file paths, commit and tag messages, author, committer and tagger identity, and ref names. A history rewriter needs a separate flag for each.

## Sources
- notes/items/gh-newren-git-filter-repo.md: git-filter-repo's five identity surfaces; binary blobs are skipped, so text inside images stays

## History
- 2026-11-16 b46: created from git-filter-repo
