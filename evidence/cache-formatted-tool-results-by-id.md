---
name: Replay historical tool results from a cache by call id
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Cache each formatted tool result by its tool-call id and replay historical results from that cache, not by re-reading files that may have changed, so the replayed history stays byte-stable; only current results are read fresh.

## Sources
- sources/repos/allenai__sera-cli.md: src/sera/main.py tool_result_cache

## History
- 2026-11-17 b112: created from the sera-cli repo study
