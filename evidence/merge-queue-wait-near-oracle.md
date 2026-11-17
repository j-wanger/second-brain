---
name: A speculative merge queue kept waits near an oracle's; a serial queue did not
kind: finding
attached_to:
  - {to: bind-check-to-hash, as: evidence+}
---
At 500 changes an hour, a speculative merge queue's median wait was 1.2 to 3 times an oracle's while a single serial queue's was 80 times; at 100 an hour, throughput matched the oracle.

## Sources
- notes/items/doi-org-10-1145-3302424-3303970.md: Section 8; simulated and production workloads at one company

## History
- 2026-11-16 b44: created from the SubmitQueue paper (Keeping Master Green at Scale); checking the exact state that lands stayed affordable at high landing rates
