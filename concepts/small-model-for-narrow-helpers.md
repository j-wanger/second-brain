---
name: A narrow helper role can run on a smaller model
aliases: [model size per role, cheap helper model]
kind: tradeoff
parent: null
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

## History
- 2026-11-16 f-fix-b55: created (verifier fix-b55, log 8953): the f-b51 drop of small-model-helper-enough carried the store_gap 'no idea covers sizing the model per helper role', which makes the outcome new; the superpowers line moved here from cost-beside-accuracy (verifier b57, log 8728)
- 2026-11-16 b63: small-model-labels-tool-calls (evidence+) attached from CABRA; statement unchanged
- 2026-11-16 b63: compaction-strategy-changes-hurt-some-models (evidence-) attached; statement reworded 'can run' to 'can often run', since a cheaper compaction summarizer hurt two of three models
- 2026-11-17 f-b63: small-model-labels-tool-calls detached (verifier b63, log 9807): no stronger-model comparison and not a helper role; statement unchanged
- 2026-11-17 f-b65: cheap-reviewer-tier-below-self-review now evidence+ (sizing models per role), not evidence- (verifier b65, log 10053); statement unchanged
- 2026-11-17 f-b66: small-model-labelled-review-comments detached (verifier b66, log 10246); statement unchanged
- 2026-11-17 b73: refined with the "why are coding agents so dumb" post; statement unchanged
- 2026-11-17 b75: trained-small-explorer-cheap-gain attached from FastContext; statement unchanged
