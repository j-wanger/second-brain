---
name: Let the agent address page elements by uid from a text snapshot
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Build a text accessibility-tree snapshot that gives each node a uid keyed on loader and node id, and have the agent act by uid rather than CSS selector; a uid goes stale after navigation, when the loader id changes.

## Sources
- notes/items/gh-chromedevtools-chrome-devtools-mcp.md: src/TextSnapshot.ts in chrome-devtools-mcp
- sources/repos/ChromeDevTools__chrome-devtools-mcp.md: the repo again; the tool description says prefer a snapshot over a screenshot, and the skill says take a fresh snapshot when an element is not found

## History
- 2026-11-17 b79: created from the chrome-devtools-mcp repo study
- 2026-11-17 b90: Sources line from the chrome-devtools-mcp repo
