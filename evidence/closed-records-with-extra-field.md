---
name: Record models forbid unknown fields and keep custom data in one extra field
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Make every record model reject unknown fields, and route custom data into a single extra field, so a misspelt or unplanned field fails validation instead of being silently kept or dropped.

## Sources
- notes/items/harborframework-com-docs-trajectory-format.md: every ATIF Pydantic model forbids unknown fields; custom data goes in extra

## History
- 2026-11-17 b78: created from Harbor's ATIF
