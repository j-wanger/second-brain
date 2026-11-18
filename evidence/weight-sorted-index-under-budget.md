---
name: Inject a weight-sorted one-line index cut at a byte and line budget
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
At session start inject only an index, one line per memory (name, path, abstract), sorted by weight, cut at an 8 KB budget and 120 lines, with a weight floor of 0.75; bodies are read on demand.

## Sources
- notes/items/gh-tigerless-labs-agent-memory.md: core/injection.py and core/memory_md.py, a byte prefix of MEMORY.md
- sources/repos/tigerless-labs__agent-memory.md: repo study: injection is a byte prefix of MEMORY.md cut at the last newline under 8192 bytes, never a model summary, a deterministic floor under search recall

## History
- 2026-11-16 b61: created from tigerless-labs/agent-memory
- 2026-11-18 b159: Sources line from the agent-memory repo study; statement unchanged
