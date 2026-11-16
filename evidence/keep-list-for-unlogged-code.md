---
name: Keep a list of code that must survive despite looking dead
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Exempt from automated deletion code that no liveness signal can see, such as example code and programs that run where no usage log reaches.

## Sources
- notes/items/testing-googleblog-com-2023-04-sensenmann-code-deletion-at-scale-html.md: Sensenmann's block-list
- notes/items/yunjeongiya-github-io-posts-035-en.md: an always-alive list of framework-annotated classes, entities, schedulers, initializers and test folders; names in string literals are not flagged

## History
- 2026-11-16 b40: created from Google's Sensenmann post
- 2026-11-16 b40: Sources line from the dead-code slash-command post
