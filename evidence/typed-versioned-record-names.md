---
name: Name records by type and id, with a type-and-version header
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Name each stored record `<type>/<id>` and give it a two-field header of type and version, so records list by type without an index and a format change is detectable.

## Sources
- notes/items/radicle-xyz-guides-protocol.md: proposed from Radicle's typed collaborative objects; a naming rule, not code

## History
- 2026-11-16 b40: created from Radicle's protocol guide
