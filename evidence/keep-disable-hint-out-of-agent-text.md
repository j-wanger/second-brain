---
name: Keep the way to disable a check out of agent-facing failure text
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
A check's failure message shown to an agent names the problem and the fix, but not the config line that disables the check; that escape hatch stays with the owner.

## Sources
- notes/items/nx-dev-docs-concepts-sync-generators.md: Nx's crash message includes the disabling config line; the note's rule, unobserved

## History
- 2026-11-16 b39: created from the Nx sync generators docs
