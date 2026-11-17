---
name: Grep retrieval cost far less time than building a code graph
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A graph retriever needed about 91 s to build a graph for a 100K-line repository and 7 s per query; grep took about 0.02 s, plus about 5 s for a model to write the commands.

## Sources
- notes/items/arxiv-org-abs-2601-23254.md: GrepRAG intent and section 6; a distilled small model wrote commands in about 1.3 s

## History
- 2026-11-17 b80: created from GrepRAG
- 2026-11-17 f-b80: 'while scoring higher' removed (verifier b80, log 12247): the note reports no accuracy for the graph retriever
