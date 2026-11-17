---
name: Show a page as a compact ref-tagged text tree
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Render the accessibility tree as an indented text tree tagging elements with refs; optionally keep only interactive nodes plus their ancestors, and add elements that act clickable without an ARIA role.

## Sources
- notes/items/gh-vercel-labs-agent-browser.md: cli/src/native/snapshot.rs take_snapshot, compact_tree, find_cursor_interactive_elements

## History
- 2026-11-17 b81: created from vercel-labs/agent-browser
