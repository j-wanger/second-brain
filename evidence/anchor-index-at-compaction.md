---
name: Append a mechanical index of exact identifiers at compaction
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
At compaction, harvest exact identifiers (commit hashes, ids, paths, error strings, URLs) from the compacted region with regexes, no model, ranked by frequency within a character budget, and append them so the summarizer cannot paraphrase them away.

## Sources
- sources/repos/NousResearch__hermes-agent.md: context_compressor.py anchor ledger, 7,000-character budget, also a map for session search

## History
- 2026-11-17 b100: created from the Hermes Agent repo study
