---
name: Score candidates on a small set first, the full set only above a bar
aliases: [staged evaluation, cheap screen before full scoring]
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Run each new candidate on a few tasks first; only those above a bar go on to a larger set, and only top-ranked ones to the full benchmark.

## Sources
- notes/items/arxiv-org-abs-2505-22954.md, notes/items/gh-jennyzzt-dgm.md: Darwin Godel Machine runs about 10 tasks, then 60 above 40%, then 200 only for the archive's top two
- notes/items/arxiv-org-abs-2507-19457.md: GEPA scores a child on the parent's minibatch and runs the full Pareto set only if it beats the parent there
- notes/items/arxiv-org-abs-2506-13131.md: AlphaEvolve's cascade of rising-cost tests, each a threshold to clear
- notes/items/arxiv-org-abs-2610-21244.md: JevHarness accepts a child only on strict improvement on the parent's minibatch, then runs full validation
- notes/items/gh-algorithmicsuperintelligence-openevolve.md: cascade evaluation; stage 1 thresholds 0.5, 0.75 and 0.9 gate stages 2 and 3
- notes/items/gh-rsi-gear-gear.md: about 8% of tasks (parent failures plus one passing control), then a 40% bridge, then all; ties advance
- notes/items/arxiv-org-abs-2506-13131.md: AlphaEvolve's evaluation cascade of tests of rising cost; a candidate must clear each threshold before the next
- notes/items/arxiv-org-abs-2610-21244.md: JevHarness accepts a child only on strict improvement on the parent's minibatch, then runs full validation
- notes/items/gh-algorithmicsuperintelligence-openevolve.md: cascade evaluation; stage 1 thresholds 0.5, 0.75 and 0.9 gate stages 2 and 3
- notes/items/gh-tencent-skillhone.md: SkillHone scores validation only past a probe gate; test runs once after selection

## History
- 2026-11-16 b6: created from Darwin Godel Machine
- 2026-11-16 b6: Sources line from GEPA; statement unchanged
- 2026-11-16 b16: Sources line from AlphaEvolve; statement unchanged
- 2026-11-16 b18: Sources line from System1-Arena; statement unchanged
- 2026-11-16 b20: Sources line from OpenEvolve
- 2026-11-16 b21: DGM repo study added to the DGM paper's Sources line (same mechanism; body near cap); statement unchanged
- 2026-11-16 b23: Sources line from Gear; JevHarness and AlphaEvolve glosses shortened for room, off-topic clause cut; statement unchanged
- 2026-11-16 b24: gained a Sources line from SkillHone
- 2026-11-16 b24: JevHarness gloss lost its whole-spec-rewrite remark (not about staged scoring) to make room under the body cap
