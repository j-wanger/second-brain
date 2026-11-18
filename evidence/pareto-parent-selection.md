---
name: Pick parents by how many instances each candidate leads
aliases: [Pareto candidate selection, illumination]
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
For each validation instance, record which candidates score best on it; prune candidates dominated on every instance; sample a parent in proportion to the number of instances it leads.

## Sources
- notes/items/arxiv-org-abs-2507-19457.md: GEPA select_program_candidate_from_pareto_front, remove_dominated_programs
- notes/items/gh-gepa-ai-gepa.md: GEPA's select_program_candidate_from_pareto_front with dominance pruning; parents sampled in proportion to examples won
- notes/items/gh-rsi-gear-gear.md: Gear's gepa/parents.py keeps a candidate that is uniquely best on some task, prunes redundant members from the worst aggregate up, and weights by task weight won
- sources/repos/ccsnow127__SpecForge.md: SpecForge pareto_archive.py dominates on (entities solved, pass rate) and weights front nodes by entities each is best at
- sources/repos/gepa-ai__gepa.md: gepa_utils.py removes a candidate while every front it covers has another survivor and samples parents by how many fronts each leads (unmeasured)

## History
- 2026-11-16 b6: created from GEPA
- 2026-11-16 b8: Sources line from GEPA; statement unchanged
- 2026-11-16 b23: Sources line from Gear; statement unchanged
- 2026-11-17 b118: Sources line from the SpecForge repo; statement unchanged
- 2026-11-17 b127: Sources line from the GEPA repo study; statement unchanged
