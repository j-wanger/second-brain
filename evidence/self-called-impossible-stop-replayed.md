---
name: Stopping failed runs at the model's own impossible call saved tokens at a success cost
kind: finding
attached_to:
  - {to: early-stop-pays-above-break-even, as: evidence+}
---
Cutting each failed trajectory at the model's first "impossible" call saved 28.2% to 64.1% of failed-run tokens at a 1.6 to 4.2 point success cost; false aborts reached 14.8% for one model on one environment.

## Sources
- notes/items/arxiv-org-abs-2606-00198.md: Tables 3 and 6; computed on replayed logs of runs already known to fail, not live

## History
- 2026-11-16 b67: created from BAGEN
- 2026-11-17 f-b67: moved from spend-before-the-run to early-stop-pays-above-break-even (verifier b67, log 10500): an abandon-only replay has no cold-restart arm; statement unchanged
