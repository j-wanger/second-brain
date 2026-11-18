---
name: Put the tool-use order in an always-visible tool description
kind: technique
attached_to:
  - {to: consolidate-tools-by-task, as: technique}
---
Collapse overlapping memory tools into a few, and add a parameterless tool whose always-visible description states the order to use them (search, then timeline, then fetch by ID), so the tool set teaches the workflow.

## Sources
- sources/repos/thedotmack__claude-mem.md: docs/public/architecture-evolution.mdx and src/servers/mcp-server.ts; earlier tools overlapped with about 2,500 tokens of schemas (unmeasured)

## History
- 2026-11-18 b159: created from the claude-mem repo study
