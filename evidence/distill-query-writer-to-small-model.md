---
name: Distill the search-query writer into a small model
kind: technique
attached_to:
  - {to: small-model-for-narrow-helpers, as: technique}
---
Have a frontier model write search commands over a code benchmark, and train a small model (0.6B) on that data to write the commands instead.

## Sources
- sources/repos/ZJU-ACES-ISE__greprag.md: README Option B, data from RepoBench, trains Qwen3-0.6B; no result in the repo

## History
- 2026-11-17 b109: created from the GrepRAG repo study
- 2026-11-17 f-b109: moved from agent-search-over-memory-backend to small-model-for-narrow-helpers (verifier b109, log 15511): distilling one narrow helper step into a 0.6B model is that idea
