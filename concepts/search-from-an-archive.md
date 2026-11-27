---
name: "A search may draw parents from an archive of varied variants"
aliases: ["stepping-stone archive", "open-ended search", "keep varied variants"]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: store-fills-with-the-wrong-things, role: also}
relations:
  - {to: note-is-a-bet, type: contrasts, why: "both weigh a variant's future usefulness: there, low performers may be retired; here, a lower-scoring variant may be kept when it could aid later exploration, with neither automatic"}
  - {to: self-correction-needs-external-signal, type: borrows_from, why: "the outside score that weights parents informs exploration; it is not the independent acceptance a change still needs"}
  - {to: build-on-the-surviving-parent, type: contrasts, why: "here parents may come from an archive of varied variants rather than only the best; there, under a small evaluation budget, rewriting the greedy best beat rewriting the seed, with no archive in either arm"}
---
When an agent searches over its own harness or prompts, keeping varied variants and sometimes drawing parents from them can aid exploration; it is optional, and an archive-specific benefit needs evidence that varies or removes the archive.

## Implementations
- notes/items/arxiv-org-abs-2505-22954.md, notes/items/gh-jennyzzt-dgm.md: Darwin Godel Machine keeps every agent that compiles as a chain of patches and samples parents by score times a bonus decaying per child
- notes/items/arxiv-org-abs-2507-19457.md: GEPA keeps every candidate that leads on some validation instance, prunes dominated ones, samples parents by instances led; merging two descendants added about 2%
- notes/items/arxiv-org-abs-2603-28052.md: Meta-Harness keeps every candidate's code, scores and traces with no selection rule; the proposer picks (unmeasured)
- bound: notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: a ported archive loop's gain was mostly one obvious fix and partly selection noise
- notes/items/arxiv-org-abs-2510-09023.md: an attack search keeps a MAP-Elites grid binned by length and diversity, one elite per cell, and a mutator sees eight sampled past candidates with scores
- notes/items/arxiv-org-abs-2506-13131.md: AlphaEvolve keeps programs in a MAP-Elites grid mixed with islands; a cheap model proposes in volume, a stronger one rarely; prompts co-evolve under the same evaluator
- notes/items/arxiv-org-abs-2509-19349.md: ShinkaEvolve keeps an island archive, samples parents by weight and, when no correct program exists, repairs an incorrect one, reaching circle packing in fewer than 150 evaluations
- +6 more like these: notes/items/arxiv-org-abs-2410-10762.md; notes/items/arxiv-org-abs-2603-02766.md (top-3 by one score; code default picks only the best; avoid); notes/items/gh-algorithmicsuperintelligence-openevolve.md (island grids, unmeasured); notes/items/gh-human-agent-society-reef.md (archive committed per step); notes/items/gh-microsoft-skillopt.md (no archive); notes/items/gh-proteus-evolve-proteus.md (never deletes)
- notes/items/arxiv-org-abs-2408-08435.md: agent designs are written as code, so a meta agent searches the design space itself, seeded with seven hand designs (unmeasured as a premise)
- notes/items/arxiv-org-abs-2609-37834.md: two parallel search branches, each with its own case subset and guidance, keep harnesses that solve what the leader misses, against one trajectory stuck in a local optimum
- notes/items/arxiv-org-abs-2604-11088.md: because rule effects were non-additive, one-change variants from a champion can mislead; keep the archive and test promising pairs together now and then (unmeasured)
- notes/items/arxiv-org-abs-2504-15228.md: SICA has the single best agent so far edit the next one; its authors report early ideas anchoring later ones and bad ideas being expensive (unmeasured)
- notes/items/gh-anative-lab-evoagentx.md: EvoAgentX's MAP-Elites optimizer samples a random config 20% of the time or changes one knob of an archive member, keeping it if it beats its behaviour-metric cell; each config scored once
- notes/items/gh-zou-group-textgrad.md: TextGrad prompt tuning climbs greedily, one candidate per step on three-example batches, restoring the old prompt when validation accuracy falls; no archive (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2506-02049.md: EvoGit keeps every version as a git commit, each individual a branch, with an edge only when a judge found the child no worse, so ancestry stands in for quality; no baseline or metric (unmeasured)
- notes/items/arxiv-org-abs-2506-02049.md: every 10 iterations the human's pick is broadcast to all 16 slots, wiping the population's diversity at each checkpoint (the case to avoid)
- sources/repos/ANative-Lab__EvoAgentX.md: EvoAgentX's MAP-Elites keeps the best config per cell of binned behaviour features, mutates a random elite, and samples a fresh random config with probability 0.2

- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: one selection variant keeps up to three validation-good branches, prefers the less-explored parent, and changes the champion only on a strict validation gain (unmeasured)
- sources/repos/ShengranHu__ADAS.md: the meta agent writes each new agent as a Python forward() function from the scored archive, so prompts, control flow and tool use are searched together (unmeasured as a premise)
- sources/repos/jennyzzt__dgm.md: an optional archive policy admits a child only if it scores at least the initial agent minus a 0.1 noise leeway; the default keeps every compiled child (unmeasured)
- sources/repos/rsi-gear__gear.md: each candidate slot starts from the champion with probability 0.5, otherwise samples the archive's weights, with a resume-stable deterministic generator (unmeasured)
- sources/repos/stanfordnlp__dspy.md: reflective search samples parents from the per-example Pareto frontier but returns the single highest-aggregate program; the frontier is for exploration, the aggregate for selection (unmeasured)

## Notes
- owner ruling 2026-11-19: evidence+ needs a comparison removing or varying the archive (versus greedy or single-candidate search, or an ablation); an evolutionary or reflective gain alone does not count

## History
- 2026-11-16 b6: created from Darwin Godel Machine; no hub's problem fits (closest store-fills-with-the-wrong-things); proposal self-improvement-stalls
- 2026-11-16 b6: refined with GEPA; statement unchanged; per-instance Pareto selection as a second archive design
- 2026-11-16 b6: refined with Meta-Harness; statement unchanged; an archive with parent choice left to the proposer
- 2026-11-16 b6: bound from the textbook-baselines study; statement unchanged; best-of-archive-climbs-on-noise and obvious-fix-recovers-most-loop-gain attached
- 2026-11-16 f6: statement no longer asserts that greedy search stalls (disputed by attached evidence; verifier b6); replication result moved to evidence dgm-best-agent-did-not-beat-start
- 2026-11-16 f7: primary hub moved to self-improvement-stalls (promoted f7); old hub kept as also
- 2026-11-16 b7: one-change-per-variant and dense-proxy-during-search attached (TestPrism); statement unchanged
- 2026-11-16 b7: resampling-matches-evolution attached as evidence- (textbook-baselines preprint); statement unchanged
2026-11-16 f-b7: dense-proxy-during-search detached; it is now the idea search-on-denser-proxy (verifier b7); statement unchanged
- 2026-11-16 b9: refined with The Attacker Moves Second; statement unchanged
- 2026-11-16 b16: refined with AlphaEvolve; evolve-ablations-each-hurt (evidence+) attached; statement unchanged
- 2026-11-16 b16: refined with ShinkaEvolve; evolve techniques and weighted-parents-and-bandit-beat-greedy (evidence+) attached; statement unchanged
- 2026-11-16 f-b16: evolve-ablations-each-hurt detached and dropped (verifier b16: no ablation removes the archive); statement unchanged
- 2026-11-16 f-b16: bandit-picks-proposer-model detached and dropped (verifier b16: a proposer-model bandit is not keeping variants in an archive and drawing parents from it); statement unchanged
- 2026-11-16 b19: refined with the lineage-versus-feedback factorial (counted line); parent-inheritance-beat-seed-reset (evidence+) attached, in conflict with resampling-matches-evolution; statement unchanged
- 2026-11-16 b20: refined with OpenEvolve; Sources lines on staged-evaluation and novelty-rejection-before-evaluation; statement unchanged
- 2026-11-16 f-b19: improver-repeated-own-proposals (evidence+) dropped and folded into count-repeat-proposals-by-hash (verifier b19: the source does not tie the repeats to a missing archive); statement unchanged
- 2026-11-16 f-b19: lineage-versus-feedback factorial counted line moved to the new idea build-on-the-surviving-parent, and parent-inheritance-beat-seed-reset detached to it (verifier b19, logs 2282-2283: the winning arm rewrites the greedy best so far, the foil this idea argues against, and neither arm keeps an archive); contrasts relation added; statement unchanged
- 2026-11-16 b21: stall-slot-for-untried-component (technique) attached from RRSI; statement unchanged
- 2026-11-16 b21: refined with Reef (counted line); statement unchanged
- 2026-11-16 b21: DGM repo study added to the DGM Implementations line (patch-chain lineage) and the counted line (unchecked selection code); statement unchanged
- 2026-11-16 f-b20: pure-function-selection-rules (technique) attached from OpenEvolve (verifier b20, log 2433: the strategy boundary was logged as a refine but not stored); statement unchanged
- 2026-11-16 b22: hill-climbed-skill-beat-gepa-claim (evidence-) attached and refined (counted line) from SkillOpt; statement unchanged
- 2026-11-16 f-b21: stall-slot-for-untried-component moved to search-memory-as-tested-factors (verifier b21: RRSI keeps no archive and draws no parents); statement unchanged
- 2026-11-16 f-b21: DGM selector-bug entry removed from the counted line (verifier b21: a defect in an unused selector is not an instance of improving only the current best); statement unchanged
- 2026-11-16 b23: replayable-selection-decisions (technique) attached from Proteus; statement unchanged
- 2026-11-16 b23: refined with Proteus (counted line); statement unchanged
- 2026-11-16 b23: asymmetric-bandit-over-mutators (technique) attached from the ShinkaEvolve repo; statement unchanged
- 2026-11-16 b26: refined with EvoSkill; statement unchanged; evolved-skills-raised-qa-scores (evidence+) attached
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 5 lines counted
- 2026-11-16 b27: batched-reflective-proposals (technique) attached from the batched GEPA paper; statement unchanged
- 2026-11-16 b28: best-per-goal-archive (technique) attached; statement unchanged
- 2026-11-16 b29: refined with AFlow (counted line; GEPA gloss shortened for room); statement unchanged; uniform-plus-softmax-parent-pick, workflow-search-beat-manual attached; child evolve-the-mutation-instructions and tournament-overwrites-loser, evolved-prompts-beat-baselines-unmatched, fresh-from-description-operator from Promptbreeder
- 2026-11-16 b30: two-lane-harness-proposals (technique) attached from Harness^2; statement unchanged
- 2026-11-16 f-b26: EvoSkill counted-line entry qualified as the case to avoid (verifier b26, logs 3289-3290): its frontier is a top-3 list by one score and its code default selects only the best; evolved-skills-raised-qa-scores and union-of-cells-covers-more-bugs detached (logs 3295, 3341); GEPA, AlphaEvolve and ShinkaEvolve lines reworded for room, content kept; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b41: refined with ADAS; searched-designs-beat-hand-designs (evidence+) and repair-before-scoring (technique) attached; statement unchanged
- 2026-11-16 b56: refined with the branched harness search paper; statement unchanged
- 2026-11-16 b58: refined with the rule-file study; statement unchanged
- 2026-11-16 b67: refined with the SICA paper; statement unchanged
- 2026-11-16 b67: refined with EvoAgentX; statement unchanged
- 2026-11-17 b73: refined with the TextGrad repo study; statement unchanged
- 2026-11-17 b76: refined with EvoGit; statement unchanged
- 2026-11-17 b76: bound from EvoGit; statement unchanged
- 2026-11-17 b76: third line from EvoGit (diversity wipe); statement unchanged
- 2026-11-17 f-b76: verifier b76 (log 11693): EvoGit ancestry-as-fitness bound removed; the idea never prescribes pairwise-judge ancestry as fitness; moved to gates-erode-redundant-safeguards; statement unchanged
- 2026-11-17 b86: refined with the EvoAgentX repo note; statement unchanged
- 2026-11-17 b94: refined with the AFlow repo note; statement unchanged; shuffle-and-vote-selector created for independent-verifier
- 2026-11-17 b95: refined, Implementations line from the dsh-harness-evolution repo study
- 2026-11-17 f-b94: AFlow repository line removed (verifier b94, log 13803): it restated the parent rule stored as uniform-plus-softmax-parent-pick, and AFlow is already a counted line; the b94 History line's shuffle-and-vote note concerns independent-verifier, not this idea; statement unchanged
- 2026-11-17 b105: refined with the ShinkaEvolve repo study; pick-proposer-model-by-gain created beside it; statement unchanged
- 2026-11-17 b105: refined with the ADAS repo study; statement unchanged
- 2026-11-17 b106: refined with the continual-harness-evolution repo; statement unchanged
- 2026-11-17 f-b105: ShinkaEvolve repo fix-prompt line removed (verifier b105, log 15024): a repair prompt for an archive with no correct parent instances neither keeping varied variants nor weighted parent draws; statement unchanged
- 2026-11-17 f-b106: continual-harness-evolution constants-only line moved to regularize-search-moves (verifier b106, log 15123): it limits what counts as a candidate, not where parents come from; statement unchanged
- 2026-11-17 f-b118: parallel-editors-forced-apart dropped (verifier b118); statement unchanged
- 2026-11-17 b127: batched-proposals-faster-and-better (evidence+) attached from the GEPA repo study; statement unchanged
- 2026-11-17 b133: refined with the DGM repo study; statement unchanged
- 2026-11-18 b153: Implementations line from the Gear repo study; statement unchanged
- 2026-11-18 b155: evolved-poster-skill-pass-rate (evidence+) attached from the RSIHub repo study; statement unchanged
- 2026-11-18 b157: refined with the DSPy repo study; statement unchanged
- 2026-11-18 c: merge-variants-by-behaviour demoted to technique merge-variants-by-behaviour, attached here ('combining two variants ... behaviour on examples ... predicts kept merges' is a way to carry out 'draw parents from [an archive]' when two archive members are crossed, and its own statement says merge gains were within seed noise; paper and its repo count once.)
- 2026-11-18 c: weight-parents-by-descendants demoted to technique weight-parents-by-descendants, attached here ('Weight parents by the pooled results of their lineage' is a specific weighting for 'draw parents from it, weighting good and little-explored ones'; the HGM paper and its repo count as one source.)
- 2026-11-19 f-owner: owner ruling 2026-11-19 recorded as a Notes line; evidence+ items without an archive comparison detached (17 moved to the ideas or techniques they bear on, 2 left on their other ideas); statement unchanged
- 2026-11-27 improving-the-harness closeout: aliases revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-metadata-2026-11-27.json); relation why (to note-is-a-bet) revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-metadata-2026-11-27.json); relation why (to self-correction-needs-external-signal) revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-metadata-2026-11-27.json); relation why (to build-on-the-surviving-parent) revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
- 2026-11-27 p: owner accepted proposal search-from-an-archive@improving-the-harness-walkthrough-2026-11-27; statement replaced
- 2026-11-27 improving-the-harness closeout: display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
