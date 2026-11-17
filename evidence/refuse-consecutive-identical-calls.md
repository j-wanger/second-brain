---
name: Refuse a tool call that repeats the last one too often
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Refuse a tool call whose tool name and arguments match the previous call once such consecutive repeats pass a configured maximum.

## Sources
- sources/repos/aaif-goose__goose.md: tool_monitor.rs repetition inspector; unmeasured

## History
- 2026-11-17 b109: created from the goose repo study
