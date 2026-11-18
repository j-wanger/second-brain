---
name: Score candidates on a small set first, the full set only above a bar
aliases: [staged evaluation, cheap screen before full scoring]
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Run each new candidate on a few tasks first; only those above a bar go on to a larger set, and only top-ranked ones to the full benchmark.

## Sources
- notes/items/arxiv-org-abs-2505-22954.md, notes/items/gh-jennyzzt-dgm.md: DGM: about 10 tasks, then 60 above 40%, then 200 for the archive's top two
- notes/items/arxiv-org-abs-2507-19457.md: GEPA: full Pareto set only if a child beats its parent on the parent's minibatch
- notes/items/arxiv-org-abs-2506-13131.md: AlphaEvolve's cascade of rising-cost tests, each a threshold to clear
- notes/items/arxiv-org-abs-2610-21244.md: JevHarness accepts a child only on strict improvement on the parent's minibatch, then runs full validation
- notes/items/gh-algorithmicsuperintelligence-openevolve.md: cascade evaluation; stage 1 thresholds 0.5, 0.75 and 0.9 gate stages 2 and 3
- notes/items/gh-rsi-gear-gear.md: about 8% of tasks (parent failures plus one passing control), then a 40% bridge, then all; ties advance
- notes/items/gh-tencent-skillhone.md: SkillHone scores validation only past a probe gate; test runs once after selection
- notes/items/arxiv-org-abs-2406-11695.md: MIPRO scores trials on minibatches; every 5 trials the best mean gets one full evaluation, and only fully evaluated programs can win
- sources/repos/Tencent__SkillHone.md: the repo study: a candidate must gain at least 0.02 on probe before pr_val is spent, pr_val may regress at most 0.02, and optimize never reads test
- sources/repos/TianyuCodings__JevHarness.md: the repo study: GEPA with an instance frontier, strict_improvement acceptance on the shared parent and child batch, and full validation of accepted candidates
- sources/repos/algorithmicsuperintelligence__openevolve.md: the repo study: cascade evaluation stops scoring a candidate at the first stage threshold it misses (defaults 0.5, 0.75, 0.9)
- sources/repos/gepa-ai__gepa.md: a proposal must strictly beat the parent's minibatch sum before a full validation run, and parents already perfect on the minibatch are skipped (unmeasured)
- sources/repos/jennyzzt__dgm.md: second repo study: a self-modified agent moves from the small to the medium task subset only if it resolves at least 0.4 of the small set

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
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 3 lines counted (duplicate AlphaEvolve, JevHarness and OpenEvolve lines merged; two shortened)
- 2026-11-16 b55: Sources line added, from the MIPRO paper note
- 2026-11-17 b106: Sources line from the SkillHone repo study; statement unchanged
- 2026-11-17 b106: Sources line from the JevHarness repo study; statement unchanged
- 2026-11-17 b111: Sources line from the OpenEvolve repo study; statement unchanged
- 2026-11-17 b127: Sources line from the GEPA repo study; statement unchanged
- 2026-11-17 b133: Sources line from the DGM repo study; statement unchanged
- 2026-11-18 b153: Sources line from the Gear repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20399): a second study of one repository is not a second source (verifier precedent, f-b144); Gear's local, 40% bridge and full stages are already cited; rsi-gear__gear line removed; statement unchanged
