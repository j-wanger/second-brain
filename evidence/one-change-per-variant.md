---
name: Change one field of a fixed schema per proposal
aliases: [one-change variants, bounded mutation]
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
  - {to: ablation-ladder, as: technique}
---
In a self-improvement loop, describe the strategy as a fixed schema and let each proposal change one field, with lessons stripped of task IDs, so each variant's effect can be traced to one change.

## Sources
- notes/items/arxiv-org-abs-2610-12289.md: TestHelix outer loop mutates an 11-field strategy schema, one field per proposal (App C.3.1); the evolved strategy added 4.33-4.67 points
- notes/items/gh-earendil-works-pi.md: pi patches only changed prompt sections; replacing the whole prompt causes cache misses and makes two variants differ in more than one place
- notes/items/doi-org-10-5281-zenodo-23720889.md: one loop's stacked, dependent self-edits could not be removed one at a time, which blocked ablation (preprint §5.4)
- notes/items/gh-gepa-ai-gepa.md: GEPA mutates one named text component per candidate, round-robin by default, and can merge two descendants of a common ancestor that changed different components, then test the merge
- notes/items/arxiv-org-abs-2506-13131.md: the note rejects random template variants as noise (unmeasured)

## History
- 2026-11-16 b7: created from TestPrism (TestHelix)
- 2026-11-16 b7: Sources line from pi; statement unchanged
- 2026-11-16 b7: Sources line from the textbook-baselines preprint; statement unchanged
- 2026-11-16 b8: Sources line from GEPA; statement unchanged
- 2026-11-16 b16: Sources line from AlphaEvolve; statement unchanged
