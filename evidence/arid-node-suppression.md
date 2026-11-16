---
name: Never mutate code that expert rules mark arid
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Label each syntax node arid when a hand-curated rule matches it (logging, cache lookups, deadlines, capacity hints, counters, flags); a compound node is arid only if all its children are. Never mutate arid nodes.

## Sources
- notes/items/arxiv-org-abs-2102-11378.md: Sec. 3 and Appendix A; over a hundred rules in four classes; unsound by design, which suits huge volume but loses real bugs in a small set (the note's judgment)
- notes/items/gh-stamp-project-pitest-descartes.md: Descartes skips already trivial methods by bytecode pattern (empty void, constant returns, getters and setters, pure delegation) and short methods

## History
- 2026-11-16 b25: created from Practical Mutation Testing at Scale
- 2026-11-16 f-b28: Sources line from Descartes, merged from skip-trivial-code-from-mutation (verifier b28, log 3675); statement unchanged
