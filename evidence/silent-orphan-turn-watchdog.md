---
name: Close a turn whose agent went silent without ending it
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Close a turn the agent stopped streaming without ending, when no tool call is in flight: after 120 s without progress, 20 s once end-of-turn cost accounting arrives, with a finite 30-minute floor during off-protocol work like compaction.

## Sources
- sources/repos/agent-of-empires__agent-of-empires.md: Agent of Empires' silent-orphan watchdog for its structured agent view (unmeasured)

## History
- 2026-11-17 b111: created from the Agent of Empires repo study
