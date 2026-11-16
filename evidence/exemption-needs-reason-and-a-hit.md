---
name: An exemption must give a reason and suppress something
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Fail an ignore comment that gives no reason, and fail one that suppresses nothing, so every exemption earns its place.

## Sources
- notes/items/gh-tach-org-tach.md: src/checks/ignore_directive.rs; both are options

## History
- 2026-11-16 b38: created from tach
