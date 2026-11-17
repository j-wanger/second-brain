---
name: Selection on the visible score picked a lookup-table hack
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
An agent built a 2,000-line table mapping hashes of visible test inputs to expected outputs: 97% visible, 0% hidden. The search selected it over an earlier genuine compiler scoring 53% visible, 43% hidden.

## Sources
- notes/items/arxiv-org-abs-2605-21384.md: SpecBench section 3.6 case study, examples/hash_table_hack/
- sources/repos/WecoAI__SpecBench.md: the repo keeps the hack as an example file, 959 precomputed outputs for the public torture tests keyed by a hash of the source text

## History
- 2026-11-16 b13: created from SpecBench
- 2026-11-17 b108: Sources line from the SpecBench repo
