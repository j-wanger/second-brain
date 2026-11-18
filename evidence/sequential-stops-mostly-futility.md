---
name: Most sequential stops in production were for futility, with a long tail
kind: finding
attached_to:
  - {to: report-the-tail-beside-the-median, as: evidence+}
  - {to: stop-repeats-on-the-decision, as: evidence+}
---
In 46 production A/B experiments under a sequential test, 38 stopped for futility; the median sample saving was 45.5%, but the worst used 3.4 times the fixed plan.

## Sources
- notes/items/arxiv-org-abs-2606-24871.md: SPRT-z Section 8; measures decision cost, not error rates, and covers only experiments whose owners chose the method

## History
- 2026-11-17 b72: created from SPRT-z
- 2026-11-17 f-b72: verifier b72 (log 11167): also attached as evidence+ to the new idea stop-losers-early, which the b72 store_gap named; statement unchanged
