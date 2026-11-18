---
name: A third of mined benchmark requests failed blind solvability certification
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Of 14,921 requests mined from repository history, given 8 blind attempts by one model and then 8 by another, 8,695 were solved by the first, 816 only by the second and 5,145 by neither.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: a request is certified by one passing exact contract; construction evidence, not benchmark performance; dual failure mixes unsolvable specs and hard requests

## History
- 2026-11-17 b113: created from the BOBA-bench repository
