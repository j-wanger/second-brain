---
name: Keeping routinely used tools loaded cost less than looking them up
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence-}
---
In a live A/B with 63 MCP tools, keeping routinely used tools loaded cost $0.255 against $0.284 with native tool search on a long task and $0.046 against $0.061 on a short one; each lookup re-reads the conversation.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: benchmarks/tool_search_vs_native; n=3 after warmup, medians, one model, fake MCP servers with terse schemas, so savings understate a real catalog

## History
- 2026-11-17 b130: created from the headroom repo study
