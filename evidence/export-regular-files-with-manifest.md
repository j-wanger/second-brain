---
name: Export agent output as regular files with a fixed manifest
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Copy an agent's workspace out without following symlinks, take regular files only, drop credential-bearing .git internals, size each file from its open descriptor, and add a timestamp-free manifest, or export a diff against a pinned base.

## Sources
- notes/items/gh-openhands-openhands.md: the agent server's file_router.py and git-delta export mode; unmeasured

## History
- 2026-11-16 b22: created from OpenHands
