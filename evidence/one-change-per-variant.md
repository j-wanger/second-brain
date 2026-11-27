---
name: Change one field of a fixed schema per proposal
aliases: [one-change variants, bounded mutation]
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
  - {to: ablation-ladder, as: technique}
---
In a self-improvement loop, describe the strategy as a fixed schema and let each proposal change one field, with lessons stripped of task IDs, so each variant differs by one recorded change; that diff is not causal evidence by itself.

## Sources
- notes/items/arxiv-org-abs-2610-12289.md: TestHelix mutates an 11-field strategy schema, one field per proposal; +4.33-4.67 points
- notes/items/gh-earendil-works-pi.md: pi patches only changed prompt sections, so variants differ in one place
- notes/items/doi-org-10-5281-zenodo-23720889.md: stacked, dependent self-edits could not be removed one at a time, blocking ablation (§5.4)
- notes/items/gh-gepa-ai-gepa.md: GEPA mutates one named component per candidate, round-robin, and can merge descendants that changed different components
- notes/items/arxiv-org-abs-2506-13131.md: the note rejects random template variants as noise (unmeasured)
- notes/items/arxiv-org-abs-2611-01135.md: typed prompt loci, one changed per mutation; content-hash ids make the same mutation of the same parent the same id
- notes/items/arxiv-org-abs-2410-10762.md: AFlow: one detail point, at most 5 changed lines
- notes/items/gh-ace-agent-ace.md: one-line ADD mutator (unmeasured)
- sources/repos/FoundationAgents__AFlow.md: optimize_prompt.py allows one detail point and at most 5 changed lines per modification
- sources/repos/gepa-ai__gepa.md: for programs with several prompts, the default component selector mutates one component per iteration, round-robin per candidate (unmeasured)

## History
- 2026-11-16 b7: created from TestPrism (TestHelix)
- 2026-11-16 b7: Sources line from pi; statement unchanged
- 2026-11-16 b7: Sources line from the textbook-baselines preprint; statement unchanged
- 2026-11-16 b8: Sources line from GEPA; statement unchanged
- 2026-11-16 b16: Sources line from AlphaEvolve; statement unchanged
- 2026-11-16 b19: Sources line added from the prompt-search null-result paper; older Sources lines shortened for room, content kept
- 2026-11-16 b29: Sources line from AFlow (two older glosses shortened for room); statement unchanged
- 2026-11-16 b31: Sources line from the ACE repo; statement unchanged
- 2026-11-17 b94: Sources line from the AFlow repo note
- 2026-11-17 b127: Sources line from the GEPA repo study; statement unchanged
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
