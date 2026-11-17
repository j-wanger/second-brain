---
name: Audit each memory step and class the transitions between steps
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Judge each write and read step of a memory pipeline per question as pass, fail or not observable; class adjacent observable steps as preserved, new_error, propagated or recovered; keep unobservable steps out of the step error rate's denominator.

## Sources
- sources/repos/Litmeb__RAW-RAG.md: meme_agentic_memory_step_audit.md and analyze_meme_step_trace.py; reports failed steps per question and accuracy conditioned on them

## History
- 2026-11-17 b98: created from the RAW-RAG repo study
