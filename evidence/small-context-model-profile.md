---
name: Shrink tool surface and caps for a small-context model
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
For a small-context self-hosted model, strip most built-in tool schemas from the coding CLI and cap file reads at 4000 tokens (stock 25000), MCP output at 2000 and responses at 4096.

## Sources
- sources/repos/cooperbench__CooperBench.md: agents/claude_code/adapter.py; it also disables an attribution header the code says invalidates the server's KV cache; unmeasured

## History
- 2026-11-17 b120: created from the CooperBench repo study
