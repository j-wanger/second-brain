---
name: End compressed output with a marker that names the cut and fetches it
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
  - {to: raw-value-summary-key, as: technique}
---
When output shrinks below half, store the original under a hash and end the output with a marker naming what was dropped and how to retrieve it, so the agent can judge relevance before fetching.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: CCR marker and headroom_retrieve tool; unmeasured
- notes/items/gh-vincentkoc-tokenjuice.md: tokenjuice stores the raw bytes of every rewrite as an artifact, appends a line citing its id, and offers a command that bypasses compaction for one result (unmeasured)
- sources/repos/headroomlabs-ai__headroom.md: config.py marker template gives item counts, the hash and a TTL; the proxy answers the injected retrieve tool itself
- sources/repos/vincentkoc__tokenjuice.md: hook-output.ts: compacted output ends with the stored raw artifact's fetch command, or the raw-bypass command (unmeasured)

## History
- 2026-11-16 b60: created from the Headroom repo study
- 2026-11-17 b83: Sources line added from tokenjuice
- 2026-11-17 b130: Sources line from the headroom repo study
- 2026-11-18 b162: Sources line from a second tokenjuice note; statement unchanged
