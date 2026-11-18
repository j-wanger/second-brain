---
name: Every memory carries a closed origin class; merges keep the least trusted
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Give every memory entry a closed origin class (owner, agent, system, untrusted); a merge keeps the least-trusted class, unknown provenance is never defaulted to owner, and only owner or agent entries may be consolidated.

## Sources
- sources/repos/openclaw__openclaw.md: memory-architecture.md and the memory-core promotion code (unmeasured)

## History
- 2026-11-18 b147: created from the OpenClaw repo study
