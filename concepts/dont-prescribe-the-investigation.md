---
name: Choose the simplest adequate workflow, adaptive or fixed
aliases: [prescribed-call ratio, simple harness over procedure]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: harness structure can hold a model below what it reaches alone; differs: that idea keeps or retires aids by purpose and evidence, this one chooses the simplest workflow that meets the task, adaptive or structured for a concrete reason"}
  - {to: agent-search-over-memory-backend, type: supports, why: "both report cases where the agent's own search beat a fixed retrieval design"}
---
Choose the simplest workflow that meets the task: let a capable agent adapt its steps where the route is unknown, add structure for a concrete reason, and keep required dependencies, checks, authorization and acceptance enforced.

## Implementations
- notes/items/arxiv-org-abs-2610-35767.md: a coding agent CLI in the case folder with six plain rules (read only this folder, no network or installs, do not modify data, do not guess the source dataset, always write a final report, one hour maximum)
- bound: notes/items/arxiv-org-abs-2610-35767.md: tested on read-only diagnosis with a single answer; work whose output needs independent acceptance was not tested
- notes/items/machinelearning-apple-com-research-harness-autonomous-ml-engineering.md: a one-session harness with three small runtime tools (submission, system status, background jobs) and no tree search, subagents or memory hierarchy; the authors put the leverage in the model and its runtime, not scaffolding
- notes/items/arxiv-org-abs-2509-25873.md: Lita argues a minimal agent (few tools, a short brief, no workflow block) shows a model's real coding ability, while heavy prompts carry benchmark hints and workflows hide model weakness (unmeasured claim)
- bound: notes/items/arxiv-org-abs-2509-25873.md: the authors report minimal agents failing at the first step where workflow systems succeed (no numbers given)
- sources/repos/ASSERT-KTH__agentic-evals-lab.md: an RL repair trainer has shaping rewards for shell habits (ls early, search within 10 commands) but leaves them commented out and rewards the diff alone (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a sub-agent briefing prompt gives lookups the exact command but investigations only the question, since prescribed steps become dead weight when the premise is wrong (unmeasured)

## History
- 2026-11-16 b61: created from arXiv 2610.35767; partial overlap with scaffolding-expires-with-the-model; no hub names harness structure capping a capable model
- 2026-11-16 b61: refined with Apple's minimal ML-engineering harness paper; statement unchanged
- 2026-11-16 b61: refined with Anthropic's Components of Agent Memory note; statement unchanged
- 2026-11-16 f-b61: Components of Agent Memory Implementations line removed (verifier b61, log 9501): it restated the CL-Bench result stored as record-only-failures-cut-memory-gain; statement unchanged
- 2026-11-17 f-fix-b63: search-strategies-no-difference-mle detached (verifier fix-b63, log 10365): a null effect does not show prescription doing worse; statement unchanged
- 2026-11-17 b74: refined with Lita; minimal-agent-trails-on-swe-bench attached as evidence-, four-slot-task-brief as technique; statement unchanged, since 'can do worse' already allows the loss
- 2026-11-17 b78: naming-target-path-hurt-most (evidence+) attached from TESTEVAL; statement unchanged
- 2026-11-17 b81: step-plan-category-best-for-gpt (evidence-) attached from the AGENTS.md instruction-categories study; statement unchanged, since it says only that prescribing can do worse
- 2026-11-17 f-b78: naming-target-path-hurt-most detached (verifier b78, log 11980); statement unchanged
- 2026-11-17 b86: refined with agentic-evals-lab; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-18 b152: harness-delegation-found-fewer-defects (evidence+) attached from the Reticle repo study; statement unchanged
- 2026-11-23 b178: numbered-coordination-workflow-beat-awareness-prompt (evidence-) attached from the CooperBench repo study; statement unchanged, since it says only that prescribing can do worse
- 2026-11-24 f-b188: self-chosen-roles-beat-designed-coordination re-marked mixed, not evidence+ (verifier b188, log 23574): a fixed agent order beat full autonomy by 44% and rigid structure won for weaker models; statement unchanged, since 'capable model' and 'can do worse' already allow both
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/3 (sources/owner/2026-11-26-walkthrough-harness-engineering-3-working-method.md); reviewer-accepted wording (review/harness-engineering-3-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to scaffolding-expires-with-the-model); relation why (to agent-search-over-memory-backend)
- 2026-11-27 improving-the-harness closeout: relation why (to scaffolding-expires-with-the-model) revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
