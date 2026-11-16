---
name: The choice of test-reduction algorithm barely changed the result
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Four reduction algorithms, from plain greedy to integer linear programming, changed reduced suite size by at most 5.26pp, so a simple greedy pass was as good as an optimizer.

## Sources
- notes/items/doi-org-10-1145-2635868-2635921.md: FSE 2014, Sections 2.2 and 5

## History
- 2026-11-16 b35: created from the test-suite reduction trade-offs paper
