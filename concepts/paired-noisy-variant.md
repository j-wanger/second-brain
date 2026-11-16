---
name: Make clean and noisy versions of the same input
aliases: [paired noise variant, clean vs noisy regeneration]
kind: process
parent: ablation-ladder
io: {input: "the underlying content of a task (events, spec)", operation: "generate a clean version and a noisy one (omissions, context switches, contradictions, slang) from the same content", output: "the effect of noise alone"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "isolating how much messy input hurts", conditions: "the noise must not touch the facts the task depends on (PERMA never noises first statements)", evidence: "PERMA design; clean and noisy runs reported", cost: "one extra variant per task"}
relations:
  - {to: distractor-probe, type: overlaps, why: "shared: one perturbation on otherwise fixed input; differs: this distorts the relevant content instead of adding an unrelated item"}
---
The ingredient is input noise: build a clean and a noisy version from the same underlying content, so the pair differs only in noise.

## Implementations
- notes/items/arxiv-org-abs-2603-23231.md: PERMA samples one of five noise types per session and regenerates a clean twin from the same events

## History
- 2026-11-15 b2: created from PERMA as a child of ablation-ladder
