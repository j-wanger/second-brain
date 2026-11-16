---
name: Record output that cannot be applied or parsed as an error, not zero
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a patch does not apply or a file does not parse, record an error for that item, never a zero score, so measurement failures stay apart from real results.

## Sources
- notes/items/parsimony-lasu-dev.md: Parsimony applies each patch in memory with strict context checks

## History
- 2026-11-16 b15: created from Parsimony
