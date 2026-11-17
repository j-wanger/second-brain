---
name: Cut each prompt part from the end that matters least
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Give each prompt part a fixed token budget and cut it from its least useful end: the unfinished code from the left, keeping the cursor end, and retrieved context from the right, keeping the top-ranked snippets.

## Sources
- sources/repos/ZJU-ACES-ISE__greprag.md: inference.py; defaults 16384 total, 12800 cross-file, 300 for generation; unmeasured

## History
- 2026-11-17 b109: created from the GrepRAG repo study
