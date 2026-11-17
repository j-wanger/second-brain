---
name: Multi-agent review cost followed its fixed spine, not the diff
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
Multi-agent review of a ~56-line change cost 68 orchestrator turns and 12.5M cache-read tokens for two findings, about what a 600-line change pays; gating entry to the full review cut cache-read to 6.49M.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: baseline is one real run; after the change, two live runs per host; one host exposes no token usage; the authors name the entry gate as the largest lever

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
