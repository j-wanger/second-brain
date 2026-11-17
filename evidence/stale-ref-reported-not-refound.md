---
name: Report a stale element ref instead of silently re-finding it
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When a cached element ref no longer exists, report it as stale rather than silently re-finding a node by role and name, which can act on the wrong element.

## Sources
- notes/items/gh-vercel-labs-agent-browser.md: element.rs RefMap supports both per ref; strict mode is the note's recommendation, unmeasured

## History
- 2026-11-17 b81: created from vercel-labs/agent-browser
