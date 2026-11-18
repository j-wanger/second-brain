---
name: A word-boundary regex probe scored a present section as absent
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
An eval's regex probe scored an Ownership section present in 0% of generated instruction files, because the pattern for "owner" did not match "ownership"; with the probe fixed, one system's presence rose to 1.0000.

## Sources
- sources/repos/mehedisresearch__AGIT-Template.md: summary_per_category_4systems.md, n=62; the repo's similarity table still uses the old probes

## History
- 2026-11-18 b140: created from the instruction-file study's replication repo
