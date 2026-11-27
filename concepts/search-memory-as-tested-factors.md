---
name: "Search memory may hold summaries, lessons, hypotheses or factors, with claimed effects evidenced"
aliases: [idea memory, factor memory, testable experience]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: search-from-an-archive, type: supports, why: "the archive supplies the varied candidates whose factor labels are compared; this idea decides what the search remembers about them"}
  - {to: ablation-ladder, type: borrows_from, why: "ablation, as on the ladder, is one way to investigate a factor's contribution; a score correlation alone does not establish it"}
  - {to: induce-routines-from-successes, type: overlaps, why: "shared: past runs are turned into reusable lessons; differs: here lessons may be summaries, hypotheses or factors, with any claimed effect supported by appropriate evidence"}
---
A search's memory of past candidates can hold summaries, lessons, hypotheses or named factors. Support a claimed effect with appropriate evidence, existing or new, without inferring cause from score correlation; ablation is one way to investigate.

## Implementations
- notes/items/gh-cmpnd-ai-skilled-proposer.md: every 5 journal entries a model distils free-text lessons over an accept signal inferred from later parent choice, which random parent sampling mislabels (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2610-29303.md: ExpEvolve keeps factors with a name, a code-pattern description, a type and a value set, labels every archived program per factor, and compiles admitted factors into add, remove or set actions
- notes/items/gh-maximerobeyns-self-improving-coding-agent.md: a change log where each proposed feature starts pending and the next iteration marks it worked or not from benchmark data, read by the next proposer (unmeasured)
- notes/items/gh-sakanaai-shinkaevolve.md: every 10 evaluated programs a model pass writes global insights and up to 5 recommendations into later mutation prompts, the free-text form (unmeasured)
- notes/items/gh-ace-agent-ace.md: lessons kept as one-line items with stable IDs, so a run can say which it used and an ablation can drop one (unmeasured)
- notes/items/arxiv-org-abs-2406-11695.md: MIPRO gives each stage one categorical instruction choice and one demo-set choice, and a TPE sampler scores combinations on minibatches, promoting the best mean to a full evaluation
- notes/items/arxiv-org-abs-2504-15228.md: the SICA paper copies a free-text agent_change_log.md forward every iteration for the self-editing agent to read (unmeasured)
- sources/repos/skillberry-ai__cap-evolve.md: skills/memory/wiki/SKILL.md keeps optimizer memory as a weakness graph: one node per weakness with an affected-task set frozen after discovery, linked solutions, and appended dead-end attempts so later iterations do not retry them (unmeasured)
- +2 more like these: sources/repos/MaximeRobeyns__self_improving_coding_agent.md; sources/repos/SakanaAI__ShinkaEvolve.md
- sources/repos/MaximeRobeyns__self_improving_coding_agent.md: each self-edit enters the change log as pending, its effect judged next iteration (unmeasured)
- sources/repos/SakanaAI__ShinkaEvolve.md: a running global-insights scratchpad must carry earlier insights forward and feeds recommendations into mutation prompts, barred from recommending evaluation-code changes; the free-text form (unmeasured)

## History
- 2026-11-16 b19: created from ExpEvolve; no idea held what a search should remember about its candidates (search-from-an-archive covers parent choice, induce-routines-from-successes covers lessons from successes without a score test)
- 2026-11-16 b22: refined with SICA; statement unchanged
- 2026-11-16 f-b21: stall-slot-for-untried-component (technique) attached, moved from search-from-an-archive (verifier b21); statement unchanged
- 2026-11-16 b23: refined with the ShinkaEvolve repo; statement unchanged
- 2026-11-16 b27: refined with skilled-proposer; statement unchanged
- 2026-11-16 b31: refined with the ACE repo; statement unchanged
- 2026-11-16 f-b55: refined with MIPRO's TPE credit assignment, moved from the dropped split-proposal-from-credit (verifier b55, log 8375); statement unchanged
- 2026-11-16 b67: refined with the SICA paper; statement unchanged
- 2026-11-17 b99: refined with the SICA repo study; statement unchanged
- 2026-11-17 b105: refined with the ShinkaEvolve repo study; statement unchanged
- 2026-11-18 b156: Implementations line from the cap-evolve repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-27 improving-the-harness closeout: relation why (to ablation-ladder) revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-metadata-2026-11-27.json); relation why (to induce-routines-from-successes) revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
- 2026-11-27 p: owner accepted proposal search-memory-as-tested-factors@improving-the-harness-walkthrough-2026-11-27; statement replaced
- 2026-11-27 improving-the-harness closeout: display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
