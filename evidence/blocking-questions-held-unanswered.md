---
name: Peers received blocking questions and kept working
kind: finding
attached_to:
  - {to: shared-work-view-carries-coordination, as: evidence+}
---
Over 62 timed-out blocking questions, the peer held the message in 58 yet took a median 7 more actions without replying; a longer timeout would rescue 4/61 at 120s. Marking questions BLOCKED did not correlate with pass rate.

## Sources
- sources/repos/cooperbench__CooperBench.md: CHANGELOG.md; two runs; the authors call the marker a compute-efficiency fix with no measured score effect

## History
- 2026-11-17 b120: created from the CooperBench repo study
