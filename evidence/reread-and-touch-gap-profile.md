---
name: Most big file reads are never touched again, and touch gaps are fat-tailed
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Over 81 real sessions, 35.5% of reads were re-reads (95% of those partial), 60.7% of big reads were never touched again, and the next touch came at p50 4 turns, p90 81.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: audit/maturation.py and read_maturation.py; one development corpus; set quiesce_turns=5

## History
- 2026-11-17 b130: created from the headroom repo study
