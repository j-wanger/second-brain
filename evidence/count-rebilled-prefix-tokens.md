---
name: Count re-billed prefix tokens between consecutive requests
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Monitor prompt-cache efficiency by comparing consecutive requests within one prefix epoch: re-billed tokens are the shared prompt prefix not covered by cache reads; no comparison is made across epochs, such as across a compaction.

## Sources
- sources/repos/narumiruna__pi-extensions.md: pi-cache-hit-monitor metrics.ts; unmeasured

## History
- 2026-11-18 b143: created from the pi-extensions repo study
