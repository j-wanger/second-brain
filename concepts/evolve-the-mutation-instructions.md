---
name: "Mutation instructions can evolve along with the candidates"
aliases: [hypermutation, self-referential prompt evolution, evolving mutation prompts]
kind: pattern
parent: search-from-an-archive
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: mutation-reads-the-population, type: overlaps, why: "shared: both change the proposal step, not parent selection; differs: there the proposer reads more outcomes, here the instruction that makes proposals is itself mutated and selected"}
---
Applied to the proposal step: the instructions that produce mutations can evolve with the candidates; in one study a fixed mutation prompt's gains flattened, the authors' account; that study used thousands of cheap evaluations, a scale, not a threshold.

## Implementations
- notes/items/arxiv-org-abs-2309-16797.md: Promptbreeder binds a mutation prompt to each unit and mutates it by zero- and first-order hypermutation; earlier methods with one fixed mutation prompt flattened after a few rounds (the authors' account)
- bound: notes/items/arxiv-org-abs-2309-16797.md: a run takes 1-2k fitness evaluations; where each evaluation is a full agent run, the meta level likely gets too little signal (the note's inference)
- notes/items/arxiv-org-abs-2408-08435.md: the fixed proposer prompt asks for an "interestingly new" agent in words only, with no novelty measure, so new designs may be rewordings of earlier ones (inferred from the prompt)
- sources/repos/SakanaAI__ShinkaEvolve.md: a model rewrites the task system prompt from the top programs it produced, and prompts are drawn from an archive by UCB on average improvement plus epsilon-greedy (unmeasured)
- sources/repos/microsoft__SkillOpt.md: an optimizer-side meta skill, distilled from adjacent-epoch comparisons, is prepended to every propose, merge and rank call and dropped when current evidence contradicts it (unmeasured)

## History
- 2026-11-16 b29: created from Promptbreeder as a child of search-from-an-archive (adds varying the mutation instruction, not the parent pool)
- 2026-11-16 b41: refined with ADAS; statement unchanged
- 2026-11-16 b60: refined with the Claude Code system-prompts corpus; statement unchanged
- 2026-11-16 f-b60: Claude Code system-prompts Implementations line removed (verifier b60, log 9319): seeding a mutator with mined edit types does not make the mutation instructions evolve; it was the note's untested project suggestion; statement unchanged
- 2026-11-17 b105: refined with the ShinkaEvolve repo study; statement unchanged
- 2026-11-18 b141: refined with the SkillOpt repo study; statement unchanged
- 2026-11-27 p: owner accepted proposal evolve-the-mutation-instructions@improving-the-harness-walkthrough-2026-11-27; statement replaced
- 2026-11-27 improving-the-harness closeout: display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
