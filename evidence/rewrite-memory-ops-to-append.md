---
name: Rewrite a memory model's update and delete into add and no-op in code
kind: technique
attached_to:
  - {to: append-only-memory, as: technique}
---
Enforce an append-only policy in code, not the prompt: rewrite the memory model's JSON before the library acts on it, so UPDATE becomes ADD and DELETE becomes NONE, and a malformed or non-compliant reply cannot mutate the store.

## Sources
- sources/repos/Litmeb__RAW-RAG.md: mem0_adapter.py wraps Mem0's second LLM call; an update's replacement text stays as a new fact, a delete is a no-op

## History
- 2026-11-17 b98: created from the RAW-RAG repo study
