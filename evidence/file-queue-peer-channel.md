---
name: Peer messages through a locked file queue read by cursor
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Give concurrent CLI agents two workspace scripts: send appends to one locked JSON-lines file, and receive reads past a per-agent cursor, optionally blocking up to 90 seconds, so each agent reads peer messages when it asks.

## Sources
- sources/repos/rm206__ParallACT_data_and_code.md: channel.py QueueChannel, polling every 3 seconds while waiting; unmeasured here

## History
- 2026-11-18 b153: created from the ParallACT repo study
