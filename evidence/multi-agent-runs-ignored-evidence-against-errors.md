---
name: In 95 failed runs of six multi-agent systems, evidence against the error was usually present, and in 88% of those runs no agent acted on it
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
In 95 failed runs of six multi-agent systems, faults entered early (median 0.18 of the run); 72% already held evidence against the error, in 88% of those no agent acted, and 31% flagged a deviation no response removed.

## Sources
- sources/web/arxiv-2611-13254.md: failed runs only, so no base rate from successes; corpus largely Who&When, 45% of its hand-crafted failures ended in a content-filter crash; "would have sufficed" counts are the authors' judgments

## History
- 2026-11-24 b186: created from the multi-agent failure-trajectory study
- 2026-11-24 f-b186: verifier b186: name keeps 'in 88% of those runs' instead of reading as never acted on; statement and attach unchanged
