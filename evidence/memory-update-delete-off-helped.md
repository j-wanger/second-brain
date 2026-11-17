---
name: Turning off a memory system's update and delete raised its accuracy
kind: finding
attached_to:
  - {to: append-only-memory, as: evidence+}
---
Disabling one memory system's model-driven update and delete operations improved its accuracy on long-conversation memory benchmarks.

## Sources
- notes/items/gh-litmeb-raw-rag.md: README claim; no numbers in the note
- notes/items/arxiv-org-abs-2610-30755.md: in Mem0, update and delete were 2-4% of write decisions, many duplicate or malformed; append-only raised LoCoMo accuracy from 67.36% to 69.42%
- sources/repos/Litmeb__RAW-RAG.md: README: holds in the tested Mem0 configuration only; no numbers in the repo

## History
- 2026-11-16 b60: created from the RAW-RAG repo study
- 2026-11-16 b64: Sources line from the RAW-RAG paper note
- 2026-11-17 b98: Sources line from a second RAW-RAG repo study
