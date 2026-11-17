---
name: Keep the always-loaded layer small
aliases: [paging on request, index-first memory]
kind: principle
parent: keep-loaded-context-small
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: deterministic-baseline-first, type: supports, why: the budget is enforced by code (via deterministic-memory-validator)}
  - {to: memory-timing-schedule, type: overlaps, why: "shared: preload vs fetch on request; differs: that one is the whole schedule axis, including never and on a trigger"}
---
Across sessions, the always-loaded layer holds an index and pointers, not content; the rest is fetched on request, which works only if the agent reliably fetches it.

## Implementations

- Article: always-loaded memory costs tokens each session; errors spread
- notes/items/arxiv-org-abs-2310-08560.md: MemGPT keeps external stores reachable only by search; letta-code requires a root MEMORY.md index with char budgets
- bound: notes/items/arxiv-org-abs-2409-07429.md: AWM workflows exposed as callable actions were rarely used and success fell (3.6 vs 4.8) vs prompt-at-start
- notes/items/arxiv-org-abs-2508-00031.md: GCC shows only the latest commit (K=1) and serves finer slices on request; it forces a read on resume and before merge
- bound: notes/items/arxiv-org-abs-2604-04759.md: OpenClaw agents left an installed safety skill unused despite a matching description
- bound: notes/items/arxiv-org-abs-2610-11647.md: a similar co-installed skill cut use of the intended one by 19.9 points; a same-name personal skill hid the project one (-35.0); the first skill read decided the run
- notes/items/claude-com-blog-seeing-like-an-agent.md: Claude Code replaced pre-retrieval from a vector index with Grep so the model builds its own context; skills are files that point to files
- bound: notes/items/gh-alexparamonov-pi-subagents-lite.md: a briefing sent on request only from the interactive UI never reaches headless runs (unmeasured)
- notes/items/gh-earendil-works-pi.md: pi puts only each skill's name and description in the prompt; the body is read when the model decides it applies (unmeasured)
- +11 more like these: notes/items/blog-langchain-com-evaluating-skills.md (a skill helps only if opened); notes/items/vercel-com-blog-we-removed-80-percent-of-our-agents-tools.md (files read with grep instead of injected context; needs clean docs); notes/items/gh-agentskills-agentskills.md (name and description in context, body on activation, unmeasured); notes/items/anthropic-com-engineering-equipping-agents-for-the-real-world-with-agent-skills.md (three load levels, unmeasured); notes/items/arxiv-org-abs-2610-37332.md (catalogs common to five agents; adoption, not effect); notes/items/docs-claude-com-en-docs-claude-code-memory.md; notes/items/gh-anthropics-skills.md; notes/items/gh-letta-ai-letta.md; notes/items/gh-githubnext-gh-cao-issues-1578.md (facts always, procedures on request; proposed, untested); notes/items/gh-open-inspect-background-agents.md; notes/items/gh-factory-ai-eslint-plugin.md (code kept grep-able so the agent's own search finds it; the post's top rule category, unmeasured)
- notes/items/mariozechner-at-posts-2025-11-30-pi-coding-agent.md: CLI tools with a README read on demand instead of declared tools; later, tool-server tools stay undeclared until searched, and skills show only name and description
- notes/items/seroter-com-2026-07-22-how-to-share-agentic-coding-artifacts-with-your-teammates.md: retrieval by an agent reading every session summary works for three sessions, not hundreds (the case to avoid, unmeasured)
- notes/items/addyosmani-com-blog-audit-your-agent-files.md: only skill names and descriptions load, so an unused skill costs confusion more than tokens (unmeasured)
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: task docs live in separate files listed in the root with one-line descriptions; file:line pointers replace pasted snippets, which go stale (unmeasured)
- notes/items/aider-chat-2023-10-22-repomap-html.md: aider's repo map shows full text only for files being edited and a signature-only skeleton of the code they call, within a fixed token budget, since the model needs a subsystem's API, not its body (unmeasured)
- notes/items/gh-ast-grep-ast-grep.md: ast-grep outline lists a file's top-level symbols and signatures, with views from names to expanded and JSON output, stopping at items and members (unmeasured)
- notes/items/gh-zhen-bo-smell-check.md: an audit skill keeps an 80-line procedure file and loads rule detail from reference files only when the enabled rules need it (unmeasured)
- notes/items/anthropic-com-engineering-claude-code-best-practices.md: path-scoped rules load only for matching files, and procedures sit in skills that cost only a name and description until used (unmeasured)
- notes/items/anthropic-com-engineering-effective-context-engineering-for-ai-agents.md: just-in-time context: the agent holds light identifiers such as file paths and loads data with tools when needed; a hybrid loads the instructions file up front; runtime exploration is slower and can waste context on dead ends (unmeasured)
- notes/items/arxiv-org-abs-2602-20478.md: a 679-line always-loaded constitution holds conventions, build commands, checklists and known failure modes as well as tables routing to 19 agent specs and 34 subsystem specs served on demand; a partial instance (experience report, no controls)
- notes/items/arxiv-org-abs-2602-20478.md: its author claims long, domain-heavy on-demand specs beat short generic ones; over half of each specialist spec is domain knowledge (unmeasured)
- bound: notes/items/arxiv-org-abs-2605-15184.md: load-bearing facts go inline, since a weaker model may not open and use a file it is pointed to; file delivery is a variant to test (inferred, untested)
- notes/items/arxiv-org-abs-2606-15828.md: a smell catalogue names rarely needed procedures loaded every session (Skill Leakage) and says they belong on request; nobody has measured it (unmeasured)
- notes/items/cursor-com-blog-dynamic-context-discovery.md: one harness over many models gives names up front and bodies in files (tool output, history, skills, tool descriptions) for the agent to search, betting a capable model finds what it needs
- bound: notes/items/cursor-com-blog-dynamic-context-discovery.md: a history pointer helps only when the agent knows a detail is missing; a forgotten practice does not feel missing, so standing practices belong in the tool that acts (inferred from one drift case)
- notes/items/docs-continue-dev-reference-deprecated-codebase.md: Continue took embeddings retrieval that pushed snippets into the prompt out of its defaults; in agent mode the model pulls context itself with read, grep, glob and ls tools (product judgement, no published measurement)
- notes/items/gh-hkuds-nanobot.md: only skill names and descriptions enter the prompt; the agent reads a skill file with read_file when needed (unmeasured)
- notes/items/gh-openai-skills.md: skills load in three levels: name and description always in context, the body on trigger, references and scripts only when needed (unmeasured)
- notes/items/openai-com-index-harness-engineering.md: one large instructions file crowded out the task, rotted and could not be checked; it was replaced by a roughly 100-line map injected at start, with deep docs in a structured tree (self-reported, no control)
- bound: notes/items/anthropic-com-engineering-advanced-tool-use.md: rules cannot be fetched on request like tools: an agent that forgot a rule never searches for it, and search misses even plain requests; push rules by the event, through a hook or guard (inferred)
- notes/items/arxiv-org-abs-2605-07937.md: models ask late or never, so context offered only on request may behave like late or absent context; log when each on-request item is pulled, as a share of the run (inferred)
- notes/items/arxiv-org-abs-2607-17598.md: the winning shape was one level, an index at start and bodies on request; a second routing level never helped
- bound: notes/items/arxiv-org-abs-2607-17598.md: on-request disclosure buys context, not capability; it changes cost, and helps accuracy only once the material outgrows what the agent can find by reading or grep
- notes/items/forum-cursor-com-t-are-my-memories-gone-144057.md: Cursor's agent-requested rule mode keeps a short description in context and loads the rule body only on demand (unmeasured)
- bound: notes/items/liao-gg-blog-agents-dont-need-memory.md: fetching on request fails for what the agent does not know it lacks: it cannot search for what it does not know is missing (unmeasured)
- notes/items/gh-badlogic-pi-skills.md: pi-skills folders load only name and description; the body, with its tool-use advice, is read when the agent opens the skill (unmeasured; the repo has no evaluation)
- notes/items/gh-yamadashy-repomix.md: Repomix's MCP read and grep tools turn a packed repo into an artifact the agent searches on request, not a start-of-session dump (unmeasured)
- notes/items/gh-trailofbits-claude-code-config.md: a short global instruction file plus rule files with paths front matter that load only when a matching file is touched (unmeasured)
Implementations

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b1: refined from MemGPT; added "fetched on request", since MemGPT shows the other half of the idea (lookup instead of preload) and its limit (weak models stop looking)
- 2026-11-15 b1: bounded by AWM; statement unchanged, conditions now say on-request fails when the agent does not know it should ask
- 2026-11-15 b2: refined with GCC; statement unchanged; forcing the read at fixed points (resume, merge) is one answer to agents not knowing when to ask
- 2026-11-15 b2: bounded with OpenClaw; on-request content unused again
- 2026-11-15 s1: placed under new parent keep-loaded-context-small, which takes the cost and error-spread sentence; overlap with bounded-recent-memory dropped (shared part is the parent); project content moved to consumption layer
- 2026-11-16 s2: hub review v2 applied (signed off): hub context-budget; statement replaced by the agreed text
- 2026-11-16 b5: bounded with One Skill Too Many; statement unchanged; on-request fetch also fails when a rival item is fetched instead
- 2026-11-16 b5: refined with "Seeing like an agent"; statement unchanged
- 2026-11-16 f4: AWM bound tag moved to the start of its line (lint format check added after verifier b4)
- 2026-11-16 b7: refined with pi; statement unchanged
- 2026-11-16 b7: policy-file-rarely-opened attached as evidence- (RepoComplianceBench); statement unchanged
- 2026-11-16 b9: rule-placement-compliance (evidence-) attached from g-harness-evals; statement unchanged
- 2026-11-16 b10: Agent Skills spec: implementation or technique added; statement unchanged
- 2026-11-16 b10: refined with Anthropic's Agent Skills post; statement unchanged
- 2026-11-16 b12: refined with Vercel's tool-removal post; statement unchanged
- 2026-11-16 b14: capped-workspace-map (technique) attached from the OpenAI Agents SDK; statement unchanged
- 2026-11-16 b17: on-demand-layout-fanout-tax (evidence-) and root-file-with-open-triggers (technique) attached from SkillJuror; statement unchanged
- 2026-11-16 b19: refined with the instruction-stack census (counted line; tail glosses shortened for room, content kept); statement unchanged
- 2026-11-16 b30: skill-gain-falls-with-realistic-access and skill-load-rate-falls-with-noise (evidence-) attached from the skills-in-the-wild benchmark; statement unchanged
- 2026-11-16 b30: flat-skill-retrieval-degrades-with-size (evidence+) attached from the skill-library lifecycle survey; statement unchanged
- 2026-11-16 b30: stub-plus-fetch (technique), on-demand-blocks-cut-input (evidence+), on-demand-no-gain-short-skill and eager-load-instruction-added-input (evidence-) attached from Skill Blocks; statement unchanged
- 2026-11-16 b30: refined with LangChain's Evaluating Skills (counted line; agentskills gloss shortened for room); skills-uninvoked-despite-prompt and must-invoke-wording-anchored (evidence-), similar-skills-misselected-at-twenty (evidence+) and skill-trigger-table-in-loaded-file (technique) attached; statement unchanged
- 2026-11-16 b31: refined with the Claude Code memory docs (counted line); statement unchanged
- 2026-11-16 b31: tiered-byte-budget-brief (technique) attached from ai-memory; statement unchanged
- 2026-11-16 b31: refined with anthropics/skills (counted line: three load levels, under-triggering noted); statement unchanged
- 2026-11-16 b31: status-query-start-brief (technique) attached from Basic Memory; statement unchanged
- 2026-11-16 b31: loaded-by-relevance-share (technique) attached from backpass; statement unchanged
- 2026-11-16 b31: refined with the Letta repo (counted line: core files pasted in full, deferred folders shown only as index path lines); statement unchanged
- 2026-11-16 b32: skill-bodies-mostly-not-rules and typed-moves-kept-retention (evidence+), example-as-specification-losses and on-demand-files-opened-rarely (evidence-), shrink-description-under-router-check and keep-core-rules-move-the-rest (technique) attached from SkillReducer; statement unchanged
- 2026-11-16 b36: bounded with pi-subagents-lite (on-request briefing never reaches headless runs); pi line moved into the counted line for room and one gloss shortened, wording only; statement unchanged
- 2026-11-16 b36: refined with the AGENTS.md curator issue (counted line); statement unchanged
- 2026-11-16 b37: refined with Open-Inspect background agents (counted line; one gloss shortened for room, wording only); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: refined with the pi post; statement unchanged
- 2026-11-16 b40: refined with Seroter's agent-artifact sharing post (overflow line); statement unchanged
- 2026-11-16 b40: refined with Osmani's agent-file audit post (overflow line); statement unchanged
- 2026-11-16 f-b36: Vercel gloss restored to its earlier wording (verifier b36, log 4868); the counted line sits past the first 8, so no room was needed; statement unchanged
- 2026-11-16 f-b36: refined with Factory's lint post (counted line, unmeasured; verifier b36 missed item): grep-able code lets the agent's on-request search find what is not loaded; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b48: refined with HumanLayer's CLAUDE.md post; statement unchanged
- 2026-11-16 b54: refined with aider's repository-map post; ranked-signature-repo-map (technique) attached; statement unchanged
- 2026-11-16 b56: refined with ast-grep; statement unchanged
- 2026-11-16 b57: refined with smell-check; statement unchanged
- 2026-11-16 b58: refined with the Claude Code best practices page; statement unchanged
- 2026-11-16 b58: refined with Anthropic's context engineering post; statement unchanged
- 2026-11-16 b58: refined with Codified Context (two lines); statement unchanged
- 2026-11-16 b58: bound added from the grep-vs-vector harness paper; file-delivery-cut-accuracy attached; statement unchanged
- 2026-11-16 b59: refined with the AGENTS.md smells paper; statement unchanged
- 2026-11-16 b59: refined with Cursor's dynamic context discovery post; statement unchanged
- 2026-11-16 b59: refined with Continue's deprecated @Codebase page; statement unchanged
- 2026-11-16 b60: refined with gbrain and nanobot; per-turn-memory-pointers attached, per-turn-rule-beat-startup-file attached as evidence-; statement unchanged
- 2026-11-16 b60: refined with openai/skills; when-to-use-in-description-only attached; statement unchanged
- 2026-11-16 b61: refined with OpenAI's harness engineering post; statement unchanged
- 2026-11-16 b61: bound added from Anthropic's advanced tool use post; statement unchanged
- 2026-11-16 f-b58: 2602.20478 line now says the always-loaded file also holds content (conventions, build commands, checklists, failure modes), a partial instance (verifier b58, log 8897); statement unchanged
- 2026-11-16 b63: refined with the clarification-timing paper; statement unchanged
- 2026-11-16 b63: flat-skill-pack-matched-raw, always-loaded-descriptions-collapsed (evidence+) and disclosure-lost-on-chinese-qa (evidence-) attached and refined with the progressive-disclosure paper; statement unchanged, since it claims no accuracy gain
- 2026-11-16 b64: refined with the Cursor Memories thread; statement unchanged
- 2026-11-16 f-b61: bound added from Liao's post (verifier b61, missed): on-request fetch fails for what the agent does not know it lacks; statement unchanged
- 2026-11-17 b71: refined with pi-skills; statement unchanged
- 2026-11-17 b71: refined with Repomix; statement unchanged
- 2026-11-17 b73: refined with the Trail of Bits Claude Code config study; statement unchanged
notes/items/gh-wedow-ticket.md: a task tracker stores one markdown file per ticket so an agent greps and reads only the ticket it needs; the README says agents had dumped ten-thousand-character JSONL lines into context (unmeasured)
