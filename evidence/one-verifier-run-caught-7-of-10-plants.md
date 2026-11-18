---
name: One batch-verifier run caught 7 of 10 planted ingest errors
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: planted-ground-truth, as: evidence+}
---
One verifier run caught 7 of 10 errors planted among 133 judged ingest decisions (0.70, 95% interval 0.348 to 0.933), with 2 false alarms on 123 unplanted lines; 3 catches were lines already marked unclear.

## Sources
- sources/runs/run-verifier-planted-b22.md: own run; one planted run, 10 plants, one batch, not preregistered

## History
- 2026-11-18 b166: created from own run run-verifier-planted-b22
