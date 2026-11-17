---
name: Reproduce the slow CI leg's failure class on the fast leg
kind: technique
attached_to:
  - {to: test-under-users-conditions, as: technique}
---
When a failure class seen only on a slower or post-merge platform leg breaks main, inject its condition on the fast leg, such as pointing the temp directory at a symlink.

## Sources
- notes/items/gh-agent-of-empires-agent-of-empires.md: a macOS-only temp-symlink bug broke main twice while the macOS leg ran only after merge; the Linux leg now sets TMPDIR to a symlink

## History
- 2026-11-16 b44: created from Agent of Empires; the hard condition is injected in tests instead of waiting for the platform that shows it
