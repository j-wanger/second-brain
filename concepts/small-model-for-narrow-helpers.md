---
name: A narrow helper role can run on a smaller model
aliases: [model size per role, cheap helper model]
kind: tradeoff
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: match-compute-to-difficulty, type: overlaps, why: "shared: spend model capacity where the job needs it; differs: that one picks samples, search or revision per task, this one the model size per role"}
---
A helper doing one narrow job for a main agent, such as returning the line ranges or edit blocks it asks for, can often run on a smaller model than the main agent with little loss. Size models per role.

## Implementations
- notes/items/arxiv-org-abs-2604-26102.md: SWE-Edit's viewer and editor are stateless calls to GPT-5-mini under a GPT-5 main agent
- notes/items/gh-obra-superpowers.md: models assigned by role, cheapest for transcription and a mid-tier floor for reviewers because cheap models take 2-3x the turns (stated without method or sample)
- notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: frontier models do grep-level work and the agent never proposes a cheaper or stronger model; the author asks for per-task routing (anecdote)
- notes/items/arxiv-org-abs-2506-02153.md: a position paper argues most agent calls are narrow, repetitive and format-bound, so small models can take them and large ones keep the open-ended parts (unmeasured; its 40-70% replacement estimates have no method)
- sources/repos/AlexITC__expense-tracker.md: reviewers run on a cheaper model than the coder, since each scope is tiny (unmeasured)
- sources/repos/EveryInc__compound-engineering-plugin.md: each subagent gets a named cost tier (extraction, generation, ceiling) declared once per skill, so model names never appear in skill text (unmeasured)
- sources/repos/Human-Agent-Society__reef.md: per-turn gates (risk check before a tool call, stuck checks, skill selection, keep-or-drop pruning of whole blocks) run on a cheap classifier-style model, not a chat model (unmeasured)
- sources/repos/championswimmer__pi-context-prune.md: pi-context-prune's summarizer is a separate configurable model call, 1-3 bullets per tool call over results cut to 2000 characters; the README advises the smallest, fastest model on the plan (unmeasured)
- +6 more like these: notes/items/arxiv-org-abs-2506-02153.md; sources/repos/githubnext__gh-cao.md; sources/repos/kenn-io__agentsview.md; sources/repos/loversky02__Agent-as-a-Router.md
- notes/items/arxiv-org-abs-2506-02153.md: under code agency, where controller code orchestrates and the model fills slots, every call is a small-model candidate; long open-ended coding agents stay with large models (unmeasured)
- notes/items/arxiv-org-abs-2506-02153.md: a logger on every model and tool call, tagged by role and task, yields training data and makes later model-size questions answerable from real calls (unmeasured)
- notes/items/arxiv-org-abs-2506-02153.md: the paper claims a 7bn model is 10-30x cheaper to serve than a 70-175bn one and a LoRA fine-tune takes a few GPU-hours (argued, unmeasured)
- sources/repos/githubnext__gh-cao.md: a token-optimizer prompt scores prompt sections for offloading to smaller-model sub-agents on independence, small-model adequacy, parallelism and size, recommending at most 3 and only when the gain is material (unmeasured)
- sources/repos/kenn-io__agentsview.md: agentsview delegates past-conversation recall to a haiku sub-agent with two read tools that returns cited evidence of at most 1,000 words (unmeasured)
- sources/repos/loversky02__Agent-as-a-Router.md: the router that picks a coding model per task is itself a cheap model, since it should cost less than the models it routes to (unmeasured)
- bound: sources/repos/qybaihe__mu.md: a small local judge was removed from screening tool output, being slow there with wrong verdicts; a larger judge or code rules do it instead (unmeasured)

## History
- 2026-11-16 f-fix-b55: created (verifier fix-b55, log 8953): the f-b51 drop of small-model-helper-enough carried the store_gap 'no idea covers sizing the model per helper role', which makes the outcome new; the superpowers line moved here from cost-beside-accuracy (verifier b57, log 8728)
- 2026-11-16 b63: small-model-labels-tool-calls (evidence+) attached from CABRA; statement unchanged
- 2026-11-16 b63: compaction-strategy-changes-hurt-some-models (evidence-) attached; statement reworded 'can run' to 'can often run', since a cheaper compaction summarizer hurt two of three models
- 2026-11-17 f-b63: small-model-labels-tool-calls detached (verifier b63, log 9807): no stronger-model comparison and not a helper role; statement unchanged
- 2026-11-17 f-b65: cheap-reviewer-tier-below-self-review now evidence+ (sizing models per role), not evidence- (verifier b65, log 10053); statement unchanged
- 2026-11-17 f-b66: small-model-labelled-review-comments detached (verifier b66, log 10246); statement unchanged
- 2026-11-17 b73: refined with the "why are coding agents so dumb" post; statement unchanged
- 2026-11-17 b75: trained-small-explorer-cheap-gain attached from FastContext; statement unchanged
- 2026-11-17 b76: refined with Small Language Models are the Future of Agentic AI; statement unchanged
- 2026-11-17 b76: second line from the same paper (code agency); statement unchanged
- 2026-11-17 b76: third line from the same paper (per-call logging); statement unchanged
- 2026-11-17 b76: fourth line from the same paper (cost claim); statement unchanged
- 2026-11-17 b81: fast-search-subagent-same-solves-less-time (evidence+) attached from Cognition's SWE-grep post; statement unchanged
- 2026-11-17 b87: refined with the expense-tracker repo note; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the compound-engineering plugin repo study
- 2026-11-17 b95: refined, Implementations line from the Reef repo study
- 2026-11-17 b118: refined with the pi-context-prune repo study; statement unchanged
- 2026-11-17 b128: refined with the Central Agentic Ops repo study; statement unchanged
- 2026-11-17 b133: refined with the mdsmith repo study; statement unchanged
- 2026-11-17 b134: refined with the agentsview repo study; statement unchanged
- 2026-11-18 f-b133: jeduden__mdsmith line removed (verifier b133, log 18368): the source sizes the main implementing agent per task by declared difficulty, which is choosing compute per task, not sizing narrow helpers per role; not moved to match-compute-to-difficulty, which is at its body cap
- 2026-11-18 b152: trained-small-flagger-beat-prompted-base (evidence+ and evidence-) attached from the Governance-Agents repo study; statement unchanged
- 2026-11-18 c: cheapen-mechanics-not-judgment demoted to technique cheapen-mechanics-not-judgment, attached here ("Applied to cutting cost: move to a cheaper model only mechanical decisions" is the criterion for carrying out small-model-for-narrow-helpers's "Size models per role"; the per-role sizing choice is decided by the parent.)
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-23 b177: table-repair-false-accepts-by-model (mixed) attached from gbrain; statement unchanged
- 2026-11-23 b180: bound from the mu repo study's dropped local judge on tool output (removal lens, note item 48); statement unchanged
