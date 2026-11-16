---
name: Remove data in stages, blocking access before deleting
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Remove data in stages: notify its users, block access as a dry run, then delete.

## Sources
- notes/items/engineering-fb-com-2023-10-24-developer-tools-automating-dead-code-cleanup.md: Meta's data-deletion series, part 3

## History
- 2026-11-16 b35: created from Meta's SCARF post
