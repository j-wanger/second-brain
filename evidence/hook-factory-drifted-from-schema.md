---
name: A hook rule factory without boundary tests drifted from its host
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
A plugin turning rulings into hooks, tested only by smoke blocks, had 71 open issues, among them every rule loading for unhandled tools and payloads breaking under Windows encoding.

## Sources
- notes/items/gh-anthropics-claude-plugins-official.md: issue count from gh api 2026-11-09; the note also infers prompt rules read a field under the wrong name

## History
- 2026-11-16 b44: created from the hookify plugin in Anthropic's official plugin directory; code reading host payloads drifted from their real shape untested
