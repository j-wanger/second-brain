---
name: Name records by type and id, with a type-and-version header
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Name each stored record `<type>/<id>` and give it a two-field header of type and version, so records list by type without an index and a format change is detectable.

## Sources
- notes/items/radicle-xyz-guides-protocol.md: proposed from Radicle's typed collaborative objects; a naming rule, not code
- notes/items/gh-git-bug-git-bug.md: git-bug reads a version-N tree entry before parsing an operation pack and fails with its own error

## History
- 2026-11-16 b40: created from Radicle's protocol guide
- 2026-11-16 f-b40: attachment moved from answers-code-reads-go-through-typed-tools to propagate-invalidation (verifier b40, log 5729): the technique names stored records; no idea covers record naming, so it sits beside version-in-generator-name
- 2026-11-17 b72: Sources line from git-bug
