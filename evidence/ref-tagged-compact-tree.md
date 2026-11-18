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
- 2026-11-18 b162: Sources line from a second agent-browser note; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21466): sources/repos/vercel-labs__agent-browser.md line removed: the item was created in b81 from this repository's snapshot code; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
