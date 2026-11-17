---
name: Give a reviewer each hunk expanded to its function, lines tagged
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Split the diff by hunk, expand each hunk to its enclosing function with a parser, capped at 3-4x the diff size, and tag every line as added, deleted or unchanged with its line number.

## Sources
- notes/items/arxiv-org-abs-2501-15134.md: BitsAI-CR Sec 3.3, tree-sitter based

- notes/items/gh-the-pr-agent-pr-agent.md: PR-Agent extends a hunk upward to the enclosing function or class signature from the hunk header, without a parser; unmeasured

## History
- 2026-11-16 b32: created from BitsAI-CR
- 2026-11-16 b54: gained a Sources line from PR-Agent
