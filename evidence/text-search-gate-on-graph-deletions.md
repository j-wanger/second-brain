---
name: Gate graph-found deletions with a text search
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Before deleting code a dependency graph calls unreached, search the repository text for its name and drop any candidate referenced, accepting missed deletions over wrong ones; state the proof in each deletion change.

## Sources
- notes/items/testing-googleblog-com-2023-04-sensenmann-code-deletion-at-scale-html.md: SCARF's gate; the note's probe on one repository found 7 unreached modules, of which a basename search cleared 5 (children spawned by path, a config imported only by a test)

## History
- 2026-11-16 b40: created from Google's Sensenmann post
