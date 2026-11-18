---
name: "1000 always-loaded tokens cost well under a cent per session"
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
Derived from 377 sessions, 1000 extra always-loaded tokens cost $0.0056 per Sonnet session and $0.0004 per Haiku session. The token price is small; whether the text changes behaviour needs runs, not arithmetic.

## Sources
- sources/repos/clirimajeti__agent-rules-bench.md: priced as one cache write plus one cache read per later turn; ancillary calls not priced; the measured tax in the large-context study was smaller and noisier than derived

## History
- 2026-11-17 b119: created from the agent-rules-bench repo study
