---
name: Usage summed across server-side tool passes was read as context size
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
For turns with server-side web search, provider usage summed every sampling pass; read as context size it showed about 160k against a real 50k and triggered compaction. The fixed derivation came within 1%, the old one 43% over.

## Sources
- sources/repos/eous__turnstone-memory.md: single live sessions and one-off probes per provider; a second provider lane was 2.04x over

## History
- 2026-11-17 b123: created from the turnstone-memory repo study
