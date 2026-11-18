---
name: Recall stored learnings on every prompt as short previews
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
On each user prompt a hook strips meta-phrases to get the intent, searches stored learnings for the top 3 within a 5 s timeout, and injects 120-character previews.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: memory-awareness.ts; the docs describe hybrid vector search, the hook runs text-only search (unmeasured)

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
