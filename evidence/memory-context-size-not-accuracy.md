---
name: Memory systems' context size did not track their accuracy
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On clean single-domain preference tasks, MemOS scored 0.811 on multiple choice with 709.1 context tokens, RAG 0.702 with 928.8, EverMemOS 0.728 with 3230.5 and Supermemory 0.655 with 94.3.

## Sources
- sources/repos/PolarisLiu1__PERMA.md: README results table; answer model set per environment file, full setup in the linked paper; no limits stated in the repo

## History
- 2026-11-17 b102: created from the PERMA repo
