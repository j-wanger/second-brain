---
name: A proxy compresses old tool output and serves a retrieve tool itself
kind: technique
attached_to:
  - {to: knowledge-moves-between-layers, as: technique}
---
A proxy replaces each oversized tool-output block with a head and tail preview and a content-hash marker, caches the original, and injects a retrieve tool it answers itself; results under 1500 tokens and file reads stay whole.

## Sources
- sources/repos/rtk-ai__rtk.md: proxy ccr pipeline and compression guide; the retrieve tool must be called alone; unmeasured

## History
- 2026-11-18 b153: created from the rtk repo study
