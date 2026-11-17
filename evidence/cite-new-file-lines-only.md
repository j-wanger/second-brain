---
name: Number only the new side of each hunk
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Show each diff hunk as a new-file block carrying line numbers and an old-file block without them, so the model cites lines in the new file only.

## Sources
- notes/items/gh-the-pr-agent-pr-agent.md: decouple_and_convert_to_hunks_with_lines_numbers and the prompt fragments; unmeasured

## History
- 2026-11-16 b54: created from PR-Agent
