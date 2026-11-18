---
name: Deduplicating byte-identical file re-reads addressed almost nothing
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
A dedup mechanism for byte-identical repeat file reads was prototyped and removed: on real traffic such repeats were 0.1% of read bytes.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: audit/reads.py and read_lifecycle.py; corpus size and agent not stated; may differ on other traffic

## History
- 2026-11-17 b130: created from the headroom repo study
