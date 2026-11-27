---
name: "One allocator fully evaluates some skipped candidates at a fixed probability, where safe"
kind: technique
attached_to:
  - {to: evaluate-some-of-what-the-filter-skips, as: technique}
---
One allocator fully evaluates a candidate its filter discards or stops early with a fixed probability (default 0.3), marked as explored to feed the filter's lessons; only candidates safe and permitted to run are eligible.

## Sources
- notes/items/arxiv-org-abs-2610-12086.md: EvoAlloc Sec. 4.3; probability swept 0 to 0.7

## History
- 2026-11-17 b77: created from EvoAlloc
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
