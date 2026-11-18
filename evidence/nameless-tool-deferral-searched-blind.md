---
name: Deferring tools without listing their names made the model search blind
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
Server-side tool deferral that gave no tool names made the model run 2-5 regex searches, each pulling about 4.7K uncached schema tokens; a client listing the deferred names loaded what it needed in one select.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: benchmarks/tool_search_vs_native; same benchmark, n=3, one model; no per-arm token table for this effect

## History
- 2026-11-17 b130: created from the headroom repo study
