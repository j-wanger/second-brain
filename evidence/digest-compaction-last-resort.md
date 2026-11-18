---
name: Compact once, into a bounded deterministic digest, as the last resort
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
If the request still does not fit after re-clipping, replace older entries with a deterministic digest capped at 10% of the window, 20% of entries earliest and 80% most recent; compact once, then end the session.

## Sources
- sources/repos/sydches__yuj.md: digest_core.py and docs/compaction.md; the session ends as context_full rather than compacting in a loop (unmeasured)

## History
- 2026-11-18 b158: created from the Yuj repo study
