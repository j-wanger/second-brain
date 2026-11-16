---
name: Run each agent session in its own hardened container
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Give each conversation its own container: a non-root user, all capabilities dropped, no-new-privileges, no core dumps, memory, CPU and process caps, a loopback-only port and only named mounts.

## Sources
- notes/items/gh-openhands-openhands.md: the agent server's docker_runtime registry.py; it sets no network restriction and keeps the model key inside, so it lacks the network half of the boundary

## History
- 2026-11-16 b22: created from OpenHands
