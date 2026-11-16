---
name: Grep-based dead-code detection flagged live code
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
Text-reference counting flagged live code as dead: a method called through an injected field and an unmatched call form in one project; in another, 8 of 30 flagged exports were imported from another file extension, one a safety list.

## Sources
- notes/items/yunjeongiya-github-io-posts-035-en.md: the post's build-caught false positives
- notes/items/yunjeongiya-github-io-posts-035-en.md: the note author's read-only reproduction on one repository; the other 22 unverified by any build

## History
- 2026-11-16 b40: created from the dead-code slash-command post
