---
name: Have the model write a few grep commands and run them in parallel
kind: technique
attached_to:
  - {to: agent-search-over-memory-backend, as: technique}
---
For code completion, have the model return at most 10 ripgrep commands as strict JSON, each from a different angle with 10-20 lines of context; run them in parallel with a 30-second timeout, excluding the current file.

## Sources
- sources/repos/ZJU-ACES-ISE__greprag.md: deepseek_generate_grep.py; rg --json output cut into per-match snippets; unmeasured in the repo

## History
- 2026-11-17 b109: created from the GrepRAG repo study
