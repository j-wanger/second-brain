---
name: The host owns the copy-out from an agent's container
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Copy agent output out of its container by wiping the target, writing your own git pointer so the container never supplies git metadata, committing with hooks disabled, and rejecting absolute and parent-directory paths.

## Sources
- notes/items/gh-dagger-container-use.md: exportEnvironment and commitWorktreeChanges; the path check was added only after a reported traversal bug (issue 337)
- notes/items/gh-trailofbits-coop.md: coop pulls into an empty host-owned 0700 staging dir, then a host copy installs from it, excluding .git in every ASCII case and refusing a non-empty destination; each pull warns the filtering is best effort

## History
- 2026-11-16 b21: created from container-use
- 2026-11-16 b24: gained a Sources line from coop
