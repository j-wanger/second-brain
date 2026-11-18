---
name: Recall returns paths and abstracts; the agent picks how deep to read
kind: technique
attached_to:
  - {to: raw-value-summary-key, as: technique}
---
Recall returns paths and one-line abstracts, not text; the agent then reads the chosen item at a depth it picks: abstract, outline, full, or the raw trace.

## Sources
- notes/items/gh-tigerless-labs-agent-memory.md: mem recall and mem read --level
- notes/items/arxiv-org-abs-2601-06789.md: MemGovern splits retrieval into two agent tools: search returns top-10 previews ranked on the index layer, read returns one full card, so the agent pays only for cards it opens
- sources/repos/QuantaAlpha__MemGovern.md: exp_search returns an ID and an issue preview per candidate; exp_read fetches one full fix experience by ID
- sources/repos/basicmachines-co__basic-memory.md: compact discovery strips bodies and excerpts, keeping ids and paths; the agent then reads chosen notes by line range (unmeasured)
- sources/repos/tigerless-labs__agent-memory.md: repo study: recall.py returns hits with name, path, abstract and anchor, 8 by default, and pastes no text

## History
- 2026-11-16 b61: created from tigerless-labs/agent-memory
- 2026-11-17 f-b72: verifier b72 (log 11181): Sources line from MemGovern, moved from memory-index-retrieve-read; statement unchanged
- 2026-11-17 b103: Sources line from the MemGovern repo study
- 2026-11-17 b116: Sources line from the Basic Memory repo note; statement unchanged
- 2026-11-18 b159: Sources line from the agent-memory repo study; statement unchanged
