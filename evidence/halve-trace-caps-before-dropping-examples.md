---
name: "Compact traces for reflection by halving caps before dropping examples"
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
Keep thoughts, tool calls and code whole; cut each tool result to its first 500 characters with a marker of how much was cut; write repeated inputs once. Over budget, halve the caps down to floors before dropping trailing examples.

## Sources
- sources/repos/cmpnd-ai__skilled-proposer.md: trajectory compaction for a prompt optimizer's reflection examples; floors of 100 and 200 characters (unmeasured)

## History
- 2026-11-17 b119: created from the skilled-proposer repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): per-part caps in one reflection prompt
