---
name: The best code retriever changed with the context budget
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
On 58 edit-ripple samples, one embedding model gave the best yield at 4k tokens, another at 8k, two tied at 16k, and a third led at 32k.

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: paper/main.tex, pplx-embed, Qwen3-Embedding-8B and Qwen3-Embedding-4B; larger budgets computed from stored top-20 files are lower bounds; the pplx run is provisional over a tokenizer warning

## History
- 2026-11-17 b124: created from the Agent Retrieval Bench repo study
