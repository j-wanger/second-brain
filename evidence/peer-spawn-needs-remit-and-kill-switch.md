---
name: "Peer-spawn tools require a remit and can be removed by one switch"
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
Tools that let a session find, read or spawn another require a stated remit, stamp a parent link on the child, and can be removed entirely, tools and prompt block alike, by one environment variable.

## Sources
- notes/items/gh-tiann-hapi.md: spawn_peer in peerTools.ts; unmeasured

## History
- 2026-11-17 b69: created from HAPI
