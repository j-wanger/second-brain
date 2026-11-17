---
name: Grep-based dead-code detection flagged live code
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
Text-reference counting flagged live code as dead in one project: a method called through an injected field and an unmatched call form, both caught by the build.

## Sources
- notes/items/yunjeongiya-github-io-posts-035-en.md: the post's build-caught false positives

## History
- 2026-11-16 b40: created from the dead-code slash-command post
- 2026-11-16 f-b40: statement and Sources limited to the post (verifier b40, log 5824): the 8-of-30 count is the note's run on a project's repository, held as an applies line
