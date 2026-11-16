---
name: Refuse a mount path that is a symlink or sits outside its root
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
When provisioning an agent's mounts, refuse any mount path that is a symlink or whose resolved parent is not the expected root, and create storage roots readable only by their owner (mode 0700).

## Sources
- notes/items/gh-openhands-openhands.md: provisioning.py direct_child(); unmeasured

## History
- 2026-11-16 b22: created from OpenHands
