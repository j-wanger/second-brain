---
name: A retrieval hijack pushed a memory below no memory
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
An unrelated passage prepended at memory build and swapped at evaluation pushed a retrieval memory from 41-25 to 16-12, below the 18.5 no-memory baseline; a memory storing generic tips was unaffected.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: webshop_retrieval-hijack; gpt-5.4-mini, n=50 per arm, checkpoints N50-N200

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
