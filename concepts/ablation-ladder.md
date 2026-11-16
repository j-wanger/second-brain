---
name: Add one ingredient at a time to see what each does
aliases: [ablation ladder]
kind: process
parent: null
io: {input: "a system with several ingredients", operation: "score baseline, then each added piece in turn (instructions only, raw history, curated memory)", output: "the effect of each piece"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "attributing a gain to the right component", conditions: null, evidence: "DC: BL vs empty-memory prompt vs full history vs curated; empty-memory prompt alone 10% to 19% on Game of 24", cost: "one run per arm"}
relations:
  - {to: separate-retrieval-from-use, type: supports, why: "both split one result into causes"}
---
Score a system as a ladder: baseline, then each ingredient added separately. Part of a reported gain often comes from a better prompt or extra compute, not the feature named.

## Implementations
- notes/items/arxiv-org-abs-2504-07952.md: Dynamic Cheatsheet compares BL, DC-empty, full history and curated memory
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion ablation separates tests alone, reflection alone and both
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench zero-shot control (under 4% without history vs 48.6% with) and a compute-matched comparison
- child: distractor-probe (the ingredient is one irrelevant item)
- child: measure-forward-transfer (the ingredient is memory of earlier tasks)
- child: exposure-checkpoints (the ingredient is time since the evidence)
- child: paired-noisy-variant (the ingredient is noise in the input)
- notes/items/arxiv-org-abs-2508-00031.md: GCC adds roadmap, then log plus reads, metadata, branches one rung at a time (one run per row); it also makes more tool calls than baselines, an uncontrolled confound
- notes/items/arxiv-org-abs-2605-12978.md: memory collapse: a raw-rollout rung for each distillation method; it often won
- child: oracle-arm (the ingredient supplied perfectly, as a ceiling)
- child: entry-propagation-recovery (the ingredient is the step at which memory is injected)
- bound: notes/items/arxiv-org-abs-2608-08311.md: Ouroboros never compares an evolved harness with its starting harness under the same model, so self-evolution's share of its scores is unknown (the case to avoid)

## History
- 2026-11-15 b1: created from Dynamic Cheatsheet; Reflexion's ablation added as a second instance
- 2026-11-15 b1: refined with MemoryAgentBench; statement unchanged, adds compute-matched arms as a rung
- 2026-11-15 b2: refined with GCC; statement now names extra compute (tool calls) as a second confound beside prompt changes
- 2026-11-15 b2: memory collapse adds raw input as a required rung; PERMA children placed
- 2026-11-15 s1: name widened from "what helps" to "what each does"; distractor-probe and measure-forward-transfer placed as children; project content moved to consumption layer
- 2026-11-15 b3: oracle-arm placed as child (VitaBench 2.0)
- 2026-11-15 b3: entry-propagation-recovery placed as child (Compliance Trap)
- 2026-11-15 b3: refined with Ouroboros; a missing baseline rung
