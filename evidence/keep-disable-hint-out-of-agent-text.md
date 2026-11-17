---
name: Keep the way to disable a check out of agent-facing failure text
status: dropped
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
A check's failure message shown to an agent names the problem and the fix, but not the config line that disables the check; that escape hatch stays with the owner.

## Sources
- notes/items/nx-dev-docs-concepts-sync-generators.md: Nx's crash message includes the disabling config line; the note's rule, unobserved

## History
- 2026-11-16 b39: created from the Nx sync generators docs
- 2026-11-16 f-b39: dropped (verifier b39, log 5543): Nx does the opposite; the keep-it-out rule is the note author's, now a a project applies line, and Nx's message is an avoid line on restraint-needs-a-missing-permission
- 2026-11-16 f-fix-b43: correction to the f-b39 History line above (verifier fix-b43, log 6786): Nx's message is an avoid line on guard-the-boundary-out-of-reach (log 6792), not on restraint-needs-a-missing-permission
