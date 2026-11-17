---
name: Repository context files add cost, not success
aliases: [AGENTS.md evaluation]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On 138 repo tasks plus SWE-bench Lite, LLM-generated context files changed success by -0.5 to -2 points (not significant) and raised cost 20-23%; developer-written files gained 2.4 points (not significant) at up to 19% more cost.

## Sources

- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: cites arXiv 2602.11988 secondhand: context files flat or slightly harmful on Python benchmarks at over 20% more cost
- notes/items/arxiv-org-abs-2611-01265.md: the boundary-contracts pilot cites Gloaguen et al. 2026 secondhand: context files did not raise task success and raised cost
- notes/items/agents-md.md: the AGENTS.md convention page; restates the abstract (no general success gain, over 20% more cost; overviews did not help); read only the abstract
- notes/items/arxiv-org-abs-2602-11988.md: four agents, no file vs generated vs developer file; agents obeyed tool instructions (uv used 1.6 vs under 0.01 times per task) yet success did not move
- notes/items/arxiv-org-abs-2610-31715.md: the census cites this study: context files did not raise task success and added over 20% cost; repo overviews did not help, rules for non-standard practices were followed (abstract only)
## History
- 2026-11-16 b5: created from the AGENTS.md evaluation paper
- 2026-11-16 b10: Sources line from the AGENTS.md format note; statement unchanged
- 2026-11-16 b52: Sources line from the boundary-contracts pilot (secondhand citation)
- 2026-11-16 b61: Sources line added from the AGENTS.md census
