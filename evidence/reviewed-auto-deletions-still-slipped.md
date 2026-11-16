---
name: Reviewed automated deletions at scale still let wrong ones through
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
Automated dead-code deletion, each change reviewed by engineers, removed over 100M lines in over 370k changes in five years, and some wrong deletions still reached production.

## Sources
- notes/items/engineering-fb-com-2023-10-24-developer-tools-automating-dead-code-cleanup.md: Meta's SCARF; no count of wrong deletions given

## History
- 2026-11-16 b35: created from Meta's SCARF post
