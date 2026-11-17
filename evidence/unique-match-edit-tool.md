---
name: Edit tool applies a change only on a unique exact match
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Make a file-edit tool take absolute paths, since relative paths broke after a directory change, and apply an edit only when the old text matches exactly once, otherwise return an error so the agent retries.

## Sources
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: followed SWE-bench post; minimal two-tool scaffold

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post
