---
name: "Extracted typed links matched grep's recall with full precision and multi-hop"
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
On an 80-page fictional graph fixture, extracted typed links reached the same relational recall as grep over page text, at 100% against 45.5% precision, and multi-hop recall 10/10 against 0/10.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval-bench.md; one deterministic synthetic fixture, single recorded run; a backlink ranking boost in the same benchmark showed no lift

## History
- 2026-11-23 b177: created from gbrain note item 39 (measurement lens)
