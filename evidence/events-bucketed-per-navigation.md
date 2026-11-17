---
name: Keep tool-observed events in per-navigation buckets with stable ids
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Collect console, network and error events into buckets per main-frame navigation, newest first, each with a stable id, keeping only the last 3 navigations, so the agent lists recent events by page load.

## Sources
- notes/items/gh-chromedevtools-chrome-devtools-mcp.md: src/collectors/PageCollector.ts; nothing links an action to the events it caused

## History
- 2026-11-17 b79: created from the chrome-devtools-mcp repo study
