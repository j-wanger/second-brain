---
name: Few skill files said when to fetch more context
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
Hand-coding 238 popular SKILL.md files, the backbone sections were Task (74%), Introduction (64%) and References (57%); guidance on when to fetch more context appeared in 2.9%.

## Sources
- notes/items/arxiv-org-abs-2607-01456.md: RQ1, Table I, two authors coding H2 sections into 13 high-level components

## History
- 2026-11-16 b59: created from the SKILL.md smells paper
- 2026-11-16 f-b59: evidence+ changed to evidence- on small-always-loaded-layer (verifier b59, log 9045): rarely saying when to fetch cuts against the reliable fetch the idea depends on; a prevalence count with no outcome, so a risk note only
