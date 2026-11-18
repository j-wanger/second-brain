---
name: Generic summaries lost read files; agents re-explored
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
Generic compaction summaries lost file contents agents had read; in one run 91% of sampled agents (63/72) re-explored into the 100-step limit. A summary quoting file:line raised re-explore coverage from 40% to 57% on a 9-segment replay.

## Sources
- sources/repos/cooperbench__CooperBench.md: CHANGELOG.md; one run for the 91%; the fix scored by a heuristic file and symbol scorer, not pass rate

## History
- 2026-11-17 b120: created from the CooperBench repo study
