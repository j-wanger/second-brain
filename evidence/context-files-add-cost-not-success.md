---
name: Repository context files add cost, not success
aliases: [AGENTS.md evaluation]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On 138 repo tasks plus SWE-bench Lite, LLM-generated context files changed success by -0.5 to -2 points (not significant) and raised cost 20-23%; developer-written files gained 2.4 points (not significant) at up to 19% more cost.

## Sources

- notes/items/arxiv-org-abs-2611-01265.md: the boundary-contracts pilot cites Gloaguen et al. 2026 secondhand: context files did not raise task success and raised cost
- notes/items/agents-md.md: the AGENTS.md convention page; restates the abstract (no general success gain, over 20% more cost; overviews did not help); read only the abstract
- notes/items/arxiv-org-abs-2602-11988.md: four agents, no file vs generated vs developer file; agents obeyed tool instructions (uv used 1.6 vs under 0.01 times per task) yet success did not move
- notes/items/arxiv-org-abs-2610-31715.md: the census cites this study: context files did not raise task success and added over 20% cost; repo overviews did not help, rules for non-standard practices were followed (abstract only)
- sources/repos/bmad-code-org__BMAD-METHOD.md: cited second-hand

## History
- 2026-11-16 b5: created from the AGENTS.md evaluation paper
- 2026-11-16 b10: Sources line from the AGENTS.md format note; statement unchanged
- 2026-11-16 b52: Sources line from the boundary-contracts pilot (secondhand citation)
- 2026-11-16 b61: Sources line added from the AGENTS.md census
- 2026-11-16 m-b59: b62 Sources line from the Vercel AGENTS.md post removed after the union merge: with the b61 census line the body reached 165 of 150 words; it is a secondhand citation of the study the agents-md.md line already restates
- 2026-11-17 b117: Sources line from the BMAD-METHOD repo study (second-hand)
- 2026-11-17 f-b117: BMAD stated limit (derivable context only) recorded as a bound on keep-loaded-context-small instead, since this body is at its word cap (verifier b117 missed item); statement unchanged
