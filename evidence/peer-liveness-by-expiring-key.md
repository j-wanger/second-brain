---
name: Detect a dead peer by a key it must keep refreshing
kind: technique
attached_to:
  - {to: coordinate-for-agent-death, as: technique}
---
Each agent refreshes an alive key with a 600s TTL every step; a lapsed key means the peer is gone, so a killed agent is detected without its cooperation and told apart from one that exited or has not started.

## Sources
- sources/repos/cooperbench__CooperBench.md: connectors/messaging.py ALIVE_TTL; a self-reported exit cannot fire when the sandbox is reclaimed; unmeasured

## History
- 2026-11-17 b120: created from the CooperBench repo study
