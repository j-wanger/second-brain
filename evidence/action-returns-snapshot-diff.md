---
name: Return what changed after an action as a diff
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
After an action, return a diff of the before and after snapshots as text lines, and a pixel-mismatch percentage for screenshots, so the agent sees what changed without rereading the page.

## Sources
- notes/items/gh-vercel-labs-agent-browser.md: cli/src/native/diff.rs

## History
- 2026-11-17 b81: created from vercel-labs/agent-browser
