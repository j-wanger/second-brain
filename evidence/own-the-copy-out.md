---
name: The host owns the copy-out from an agent's container
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Copy agent output out of its container by wiping the target, writing your own git pointer so the container never supplies git metadata, committing with hooks disabled, and rejecting absolute and parent-directory paths.

## Sources
- notes/items/gh-dagger-container-use.md: exportEnvironment and commitWorktreeChanges; the path check was added only after a reported traversal bug (issue 337)

## History
- 2026-11-16 b21: created from container-use
