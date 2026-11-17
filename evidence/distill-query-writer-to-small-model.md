---
name: Distill the search-query writer into a small model
kind: technique
attached_to:
  - {to: agent-search-over-memory-backend, as: technique}
---
Have a frontier model write search commands over a code benchmark, and train a small model (0.6B) on that data to write the commands instead.

## Sources
- sources/repos/ZJU-ACES-ISE__greprag.md: README Option B, data from RepoBench, trains Qwen3-0.6B; no result in the repo

## History
- 2026-11-17 b109: created from the GrepRAG repo study
