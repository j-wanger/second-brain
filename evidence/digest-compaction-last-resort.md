---
name: Compact once, into a bounded deterministic digest, as the last resort
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
If a request still does not fit after re-clipping, compact older entries once into a deterministic digest capped at 10% of the window (20% earliest entries, 80% most recent); if it still does not fit, end the session as context_full.

## Sources
- sources/repos/sydches__yuj.md: digest_core.py and docs/compaction.md; the session ends as context_full rather than compacting in a loop (unmeasured)

## History
- 2026-11-18 b158: created from the Yuj repo study
- 2026-11-18 f-b158: verifier b158 (log 21002): 'compact once, then end the session' said every compaction ends the session; reworded so the session ends as context_full only when the compacted request still does not fit
