---
name: Cost a large read by the turns that carry it until compaction
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Estimate a large whole-file read's cost as its tokens times the later turns that re-send it, stopping at the next compaction; where continued sessions duplicate a read, keep the smaller carry so the estimate is a floor.

## Sources
- sources/repos/YawLabs__ctxlint.md: the session audit's carry estimate (unmeasured)

## History
- 2026-11-17 b108: created from the ctxlint repo study
