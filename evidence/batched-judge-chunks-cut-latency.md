---
name: One judge request for many chunks was faster and cheaper than one per chunk
kind: finding
attached_to:
  - {to: batch-judgments-by-shared-evidence, as: evidence+}
---
Judging 16 output chunks in one request took 0.44 s and 7.6k input tokens against 1.43 s and 11.6k for 16 per-chunk requests, all verdicts correct; keeping the connection alive cut per-call latency from 0.7-1.9 s to 0.25-0.36 s.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/04-injection-points.md; one npm output, one hosted judge endpoint, single measurements

## History
- 2026-11-18 b151: created from the mu repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to batch-judgments-by-shared-evidence (consolidation): one judging call for many chunks vs one per chunk shares cost
