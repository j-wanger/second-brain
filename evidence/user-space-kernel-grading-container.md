---
name: Run the grading container on a user-space kernel with no network
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
  - {to: isolation-layer-matches-threat, as: technique}
---
Run the container holding hidden tests under a user-space kernel runtime with networking off and its writable layer in memory, so a candidate's code cannot escape through a kernel bug, reach the network or write to the host disk.

## Sources
- notes/items/gh-google-gvisor.md: runsc --network=none --overlay2=root:memory; unmeasured; syscall- and file-heavy work is slower, and the note judged it fails its subtraction test until an escape is observed

## History
- 2026-11-17 b77: created from gVisor
- 2026-11-19 b168: attached to isolation-layer-matches-threat as technique (promotion pass): a user-space kernel for untrusted candidate code; the sealed hidden tests stay with the old idea
