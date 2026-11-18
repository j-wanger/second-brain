---
name: One outside failure signal and a repair stopped compounding
kind: finding
attached_to:
  - {to: own-unchecked-output-compounds, as: evidence+}
  - {to: self-correction-needs-external-signal, as: evidence+}
---
One fixed "verification failed" message plus one repair round raised chain completion from 51% to 59%, and a repaired state no longer hurt later requests; the repair also raised the regression rate by 3-9 points.

## Sources
- notes/items/arxiv-org-abs-2611-02207.md: Verified arm; some cells are interim lower bounds
- sources/repos/amazon-agi__BOBA-bench.md: released Verified-arm records, 50.6% to 59.4%; the repair also adds 47 to 294 calls per chain

## History
- 2026-11-16 b52: created from BOBA
- 2026-11-17 b113: Sources line from the BOBA-bench repository; statement unchanged
