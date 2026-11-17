---
name: Gate graph-found deletions with a text search
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Before deleting code a dependency graph calls unreached, search the repository text for its name and drop any candidate referenced, accepting missed deletions over wrong ones; state the proof in each deletion change.

## Sources
- notes/items/testing-googleblog-com-2023-04-sensenmann-code-deletion-at-scale-html.md: SCARF's text gate for dynamic references, accepting false negatives

## History
- 2026-11-16 b40: created from Google's Sensenmann post
- 2026-11-16 f-b40: Sources line limited to SCARF (verifier b40, log 5782): the probe counts are the note's run on a project's repository, held as an applies line
