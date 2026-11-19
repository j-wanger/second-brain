---
name: Merging two verifier runs caught more subtle errors, with no false alarms
kind: finding
attached_to:
  - {to: rerun-one-checker-and-merge, as: mixed}
---
On 20 subtle planted ingest errors, merging two verifier runs caught 0.775 against 0.713 for single runs, a gain of 0.062, all on support, use and retrieval plants, with 0 false alarms on lines judged correct.

## Sources
- sources/runs/exp-verifier-subtle.md: own run, preregistered; one batch, 20 plants, one planting and one verifying model; share of unplanted lines flagged rose from 0.201 to 0.25 (control, not preregistered)

## History
- 2026-11-18 b167: created from own run exp-verifier-subtle
