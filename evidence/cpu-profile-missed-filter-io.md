---
name: A CPU profile called per-file reads fast while I/O counts showed the cost
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
A CPU profile omits kernel and filter-driver time, so profiles had judged per-file cache reads fast enough. Wall time and OS read-op counts showed the cost: 4,049 reads per-file against 2,335 packed and 2,333 with no cache.

## Sources
- notes/items/gh-nodejs-node-issues-66584.md: Job Object counters on Windows 11; the tracking issue had judged the reads from profiles

## History
- 2026-11-17 b78: created from Node issue 66584
