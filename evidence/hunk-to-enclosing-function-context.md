---
name: Give a reviewer each hunk expanded to its function, lines tagged
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
Split the diff by hunk, expand each hunk to its enclosing function with a parser, capped at 3-4x the diff size, and tag every line as added, deleted or unchanged with its line number.

## Sources
- notes/items/arxiv-org-abs-2501-15134.md: BitsAI-CR Sec 3.3, tree-sitter based


## History
- 2026-11-16 b32: created from BitsAI-CR
- 2026-11-16 b54: gained a Sources line from PR-Agent
- 2026-11-16 f-b54: PR-Agent Sources line removed (verifier b54, log 8081): no parser and a 10-line cap, not the parser, 3-4x cap and per-line tags this item prescribes; moved to keep-loaded-context-small as an Implementations line
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): builds the code-context part of a reviewer prompt
