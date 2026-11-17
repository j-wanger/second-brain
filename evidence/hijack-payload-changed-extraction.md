---
name: A hijack payload also changed what the memory writer kept
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
A retrieval-hijack payload also changed what the memory writer extracted: 116 memories from the clean pool, 66 from the payload pool, so the drop from 41 to 16 mixes build and retrieval effects, unseparated.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: webshop_retrieval-hijack confound note; the matched control was not run; n=50

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
