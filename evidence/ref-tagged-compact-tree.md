---
name: Show a page as a compact ref-tagged text tree
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Render the accessibility tree as an indented text tree tagging elements with refs; optionally keep only interactive nodes plus their ancestors, and add elements that act clickable without an ARIA role.

## Sources
- notes/items/gh-vercel-labs-agent-browser.md: cli/src/native/snapshot.rs take_snapshot, compact_tree, find_cursor_interactive_elements
- sources/repos/vercel-labs__agent-browser.md: snapshot-refs.md: actions target @eN refs; a replaced node falls back to the one element with the same role and name only when the ref was unique, else the action fails without acting (unmeasured)

## History
- 2026-11-17 b81: created from vercel-labs/agent-browser
- 2026-11-18 b162: Sources line from a second agent-browser note; statement unchanged
