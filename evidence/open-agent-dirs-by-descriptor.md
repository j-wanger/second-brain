---
name: Open agent-writable folders by descriptor, one name at a time
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Never address an agent-writable tree by path string: pin the folder by file descriptor and open one name at a time without following symlinks, since the agent can swap any name for a symlink between check and use.

## Sources
- notes/items/gh-nanocoai-nanoclaw.md: anchored-dir.ts with O_NOFOLLOW, via /proc/self/fd on Linux and /.vol on macOS; unmeasured

## History
- 2026-11-16 b22: created from a personal chat-agent repo
