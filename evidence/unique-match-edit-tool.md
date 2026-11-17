---
name: Edit tool applies a change only on a unique exact match
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Make a file-edit tool take absolute paths, since relative paths broke after a directory change, and apply an edit only when the old text matches exactly once, otherwise return an error so the agent retries.

## Sources
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: followed SWE-bench post; minimal two-tool scaffold
- notes/items/docs-claude-com-en-docs-agents-and-tools-tool-use-memory-tool.md: memory tool's str_replace must match exactly once, else an error naming the duplicate lines; paths are absolute under a virtual root
- sources/repos/Balanov__uncut.md: tools.go edit_file errors unless old occurs exactly once (supports the unique-match part)

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post
- 2026-11-17 b74: Sources line added from the Claude memory tool docs
- 2026-11-17 b89: Sources line from the repo note
