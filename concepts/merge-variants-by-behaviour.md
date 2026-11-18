---
name: Combine search variants by their behaviour, not their text
aliases: [GEPA merge, crossover of prompt variants, complementarity]
kind: pattern
parent: search-from-an-archive
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: select-changes-with-the-deployed-agent, type: supports, why: "the same merge step helped one model and hurt another"}
status: dropped
demoted_to: merge-variants-by-behaviour
---
Applied to combining two variants: behaviour on examples, such as where exactly one is right, predicts kept merges far better than prompt text. Merge gains were small, within seed noise, and a behaviour-gated merge did not beat no merge.

## Implementations
- notes/items/arxiv-org-abs-2610-34027.md: a behavioural probe waits for a plateau, skips weak or lopsided parents and ranks pairs by complementarity, the share of examples where exactly one parent is correct
- sources/repos/ChongZZZZ__GEPA_MERGE.md: adaptive_merge.py admits merge after warmup, a frontier of at least 3 and a 3-call plateau, and ranks pairs by the share of examples exactly one parent solves

## History
- 2026-11-16 b63: created from the GEPA merge diagnostic, as a child of search-from-an-archive (adds how and when to combine two parents)
- 2026-11-17 f-b63: statement reworded (verifier b63, log 9809): 'wait for a plateau and choose pairs by behaviour' was prescribed as settled, but the plateau effect sits within seed noise and the only behaviour gate tested did not beat no merge
- 2026-11-17 b90: refined with the GEPA merge repo; statement unchanged
- 2026-11-18 c: demoted to technique merge-variants-by-behaviour on search-from-an-archive: 'combining two variants ... behaviour on examples ... predicts kept merges' is a way to carry out 'draw parents from [an archive]' when two archive members are crossed, and its own statement says merge gains were within seed noise; paper and its repo count once.
