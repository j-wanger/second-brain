---
name: Flaky-test cost landed on developer attention, not compute
kind: finding
attached_to:
  - {to: fix-the-flaky-head, as: evidence+}
---
In one project, flaky tests cost at least 2.5% of developer time: investigating each red took 2:16 minutes (1.1%), repair about 1%, and manual job restarts used more runtime than all automatic reruns.

## Sources
- notes/items/mediatum-ub-tum-de-doc-1730194-1730194-pdf.md: delay and missed-bug costs set to zero on developers' word; 75% of fixes changed only the test, and the median repair ticket grew from 27 to 109 minutes over five years; a dedicated tracker took at least 78 logged hours

## History
- 2026-11-16 b39: created from the flaky-test cost case study
