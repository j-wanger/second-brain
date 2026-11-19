---
name: Trimming workers only on a cold cache saved credits in replay
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence+}
---
For workers with p50/p90 context 508K/728K and 64% of turns cold, trimming only on an expired cache at a 300K line gave 17 trims in 2.77 days, none on a warm cache, saving about 252 credits a day in replay.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: rfc-worker-context-cap.md; one operator's host, one model; offline replay, no live spend

## History
- 2026-11-18 b135: created from the KiroCrew repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to stable-prefix-for-cache (consolidation): trimming only on an expired cache avoids breaking a warm cached prefix
- 2026-11-19 f-b169: verifier b169 (log 22774): restored to keep-loaded-context-small (evidence+), kept on stable-prefix-for-cache: the saving comes from capping a huge carried context, in that idea's history scope
