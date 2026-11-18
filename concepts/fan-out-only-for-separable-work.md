---
name: Sub-agents pay only when the work separates
aliases: [dynamic concurrency, sub-agent fan-out, when to spawn sub-agents, fold subagents into the main loop]
kind: tradeoff
parent: null
hubs:
  - {hub: work-split-across-agents, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: single-writer-agents, type: overlaps, why: "shared: parallel workers on one task conflict and overwrite; differs: this weighs when a split is worth its cost at all, including read-only and checking work"}
  - {to: cost-beside-accuracy, type: supports, why: "fan-out raises token cost and runtime, so a gain must be read against that cost"}
---
A sub-agent pays only when the work separates: large reads the caller does not need, complementary parts with clear owners, alternative attempts with selection, independent checking, or measured tool confusion. On small bounded tasks fan-out raises cost and lowers success.

## Implementations
- notes/items/red-anthropic-com-2026-property-based-testing.md: 20 parallel per-module agents (unmeasured)
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents.md: subagents are for context control, not role-play (unmeasured)
- notes/items/arxiv-org-abs-2504-15228.md: SICA's coder, problem-solver and reasoner sub-agents exist mostly to discard sub-task context on return (unmeasured)
- notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: an HN user saw subagents make Codex tasks about ten times slower with worse results (anecdote, unverified)
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: one customer ran about 2x faster after folding subagents into one loop (vendor claim, no quality or cost numbers)
- notes/items/anthropic-com-engineering-effective-context-engineering-for-ai-agents.md: sub-agents work in clean windows and return condensed summaries of 1,000 to 2,000 tokens to a lead agent (unmeasured)
- notes/items/cursor-com-blog-scaling-agents.md: with optimistic concurrency and no owner, peer agents took small safe changes and avoided hard tasks (the case to avoid, anecdotal)
- notes/items/simonwillison-net-guides-agentic-engineering-patterns.md: subagents earn their place by preserving the root agent's context; a few specialists (reviewer, a test runner returning only failures, debugger), not dozens (unmeasured)
- notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: one harness split a feature into 10 subtasks and ran them one at a time, and another idles while end-to-end tests run (anecdote; separable work left serial)
- notes/items/arxiv-org-abs-2610-10263.md: three coding agents spawning sub-agents at will, against the same agents forced sequential; the benefit cases named are complementary parts with clear owners, alternative attempts with selection, independent validation
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: one loop with skills for procedure and tools for hard limits often beats a router over specialist subagents: handoffs lost context, prompts piled up conflicting rules, evals covered parts (unmeasured)
- notes/items/gh-sisyphuslabs-dori-superagent.md: a lead pane is the only voice to the person; lanes get the brief plus a fixed footer: report milestones with evidence, never talk to the human, never merge (unmeasured)
- notes/items/code-claude-com-docs-en-agent-teams.md: agent teams cost more tokens than one session or subagents; the docs fit them to split-lens review, competing hypotheses and separate files, not sequential work or same-file edits (vendor guidance, unmeasured)
- notes/items/code-claude-com-docs-en-agent-teams.md: teammates self-claim the next unblocked task from a shared list with dependencies under a file lock; dependents unblock when a task completes
- notes/items/arxiv-org-abs-2606-14066.md: FastContext hands repository exploration to a separate read-only conversation that returns only path:line-range citations, keeping raw reads out of the solver's context
- bound: notes/items/arxiv-org-abs-2606-14066.md: savings grow with repo size and time spent exploring before the first edit; small codebases leave little to explore
- bound: notes/items/arxiv-org-abs-2606-14066.md: telling the solver to trust the explorer's listing and not re-search makes any explorer miss stick; no failure analysis of misses (unmeasured)
- notes/items/arxiv-org-abs-2605-20251.md: a skill or sub-agent that only passes its input through (Wrapper Workflow) adds a hop and nothing else, a named process defect (the case to avoid)
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: an audit rubric keeps a separate context only for large unneeded reads, parallel or blind independent work, or measured tool confusion; an owner, persona, long prompt or fixed steps do not earn one
- notes/items/cognition-com-blog-swe-grep.md: SWE-grep puts code search in a separate small-model subagent that returns only files with line ranges, so the main model never sees the search trail (a context quarantine)
- notes/items/arxiv-org-abs-2608-00947.md: for work that might overlap, run in sequence; a pre-write admission gate matched plain serial execution with more machinery and a longer critical path (188 s vs 181 s)
- sources/repos/Ark0N__Codeman.md: a 9-agent planning pipeline (4 parallel analysts, synthesis, verifier, optimizer) was cut to an optional research agent and one planner; the optimizer's output had been ignored anyway (unmeasured)
- sources/repos/EveryInc__compound-engineering-plugin.md: subagents get file paths, not contents, and bulk evidence goes to a scratch dossier so the orchestrator carries only a gist; passing contents inflates every subagent prompt (unmeasured)
- sources/repos/GAIR-NLP__OpenSWE.md: OpenSWE's analyser is told the retrieval sub-agent is expensive and to call it only when information needed for the fix is clearly missing (unmeasured)
- sources/repos/OpenHands__extensions.md: per-file reviewer sub-agents are used only for large diffs (roughly 4+ files or 500+ lines) and are off by default for token cost and timeouts; nothing validates their JSON (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: fork a context-inheriting copy when the intermediate tool output is not worth keeping, judged by whether the output is needed again, not task size; reading the fork mid-flight defeats it (unmeasured)
- sources/repos/QuantaAlpha__MemGovern.md: memory retrieval can run as a subagent that searches and reads past fixes over several rounds and returns only a compact guidance summary to the coding agent (unmeasured)
- sources/repos/aerovato__operator-memory.md: under about 150 files the main agent writes the code index alone; larger codebases get one sub-agent per subindex with a fixed prompt forbidding other edits, then the main agent assembles and lints (unmeasured)
- sources/repos/aisa-group__compaction.md: tool output over 2000 lines or 50 KB is saved to a file, and when subagents are available the notice tells the agent to have one search it rather than read it whole (unmeasured)
- sources/repos/anthropics__single-agent-loop-kit.md: the audit keeps a subagent only for large unneeded reads, parallel or blind independent work, or tool overload skills cannot fix, asks first whether the tool could return less, and rejects ownership, persona or many tools (unmeasured)
- sources/repos/anthropics__skills.md: managed-agents-multiagent.md delegates only independent pieces, each in a fresh context returning only its report, so the coordinator's context stays small (unmeasured)
- bound: sources/repos/anthropics__skills.md: managed-agents-multiagent.md: for agents answering one question at a time, no checker, voter or re-check passes, however much accuracy is stressed; each multiplies the cost of every answer (unmeasured)
- sources/repos/automazeio__ccpm.md: task files declare depends_on, parallel and conflicts_with, so an orchestrator runs concurrently only tasks marked separable (unmeasured)
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD's subagent guide names the common failure: a parent that reads every file before starting subagents has already spent the tokens; parallel reviewers help only given the material and a lens, not the parent's conclusion (unmeasured)
- sources/repos/carlrannaberg__claudekit.md: claudekit research sub-agents write full reports to files and return only the path and a 2-3 sentence summary; the command claims a 90% token cut with no measurement (unmeasured)
- sources/repos/championswimmer__pi-subagent-manager.md: the root prompt's opportunistic mode delegates only parallelizable, long-running or very large work; an orchestration mode instead delegates every task (unmeasured)
- sources/repos/anthropics__single-agent-loop-kit.md: in a planted example, the one subagent kept separate was the one doing a large log read its caller did not need, about 31,200 median input tokens per call (payoff unmeasured; planted example)
- sources/repos/cyrusagents__cyrus.md: debugger and builder prompts order the agent never to read files directly for exploration, only through sub-agent tasks, loading just the files it edits (unmeasured)
- sources/repos/google-research__harness2.md: Harness2 tells its proposer a subagent fits one shape, a bounded sub-task with large input and small answer, and is a bad trade when output is as big as input (unmeasured)
- sources/repos/google__elephant-goldfish-model.md: documentation scouts read at most 50,000 bytes per directory and 300 lines per file and return JSON summaries, so the orchestrator never holds raw code (unmeasured)
- sources/repos/humanlayer__advanced-context-engineering-for-coding-agents.md: second study: subagents search and summarize in a fresh window so the parent never sees the Glob, Grep and Read noise (unmeasured)
- sources/repos/hyang0129__onlycodes.md: per-run audit subagents get explicit guardrails against known misclassifications, and clustering root causes across runs is done in the main agent, which alone sees every audit (unmeasured)
- sources/repos/javierbrea__eslint-plugin-boundaries.md: for a large codebase, an architecture skill hands raw grep extraction to a subagent that returns only an aggregated folder-to-folder edge list and notable violations (unmeasured)
- sources/repos/google__elephant-goldfish-model.md: parallel workers writing into a shared human-edited workspace each own their part: generated text only in sentinel-marked blocks, no version-control commands, scratch state in their own folders (unmeasured)

## History
- 2026-11-16 b43: created from the dynamic-concurrency study; no idea covered when splitting work across sub-agents is worth it; hub proposal work-split-across-agents written
- 2026-11-16 b43: refined with the fold-subagents post; statement widened from parallel sub-agents to any sub-agent context and the handoff cost added (unsigned, minimal rewording); folded-subagent-fewer-calls attached
- 2026-11-16 b43: refined with Cursor's scaling-agents post; statement unchanged
- 2026-11-16 f-b43: guessed-timeout line moved to wait-on-the-condition-not-time (verifier b43, log 6187): a guessed wait says nothing about whether work separates; statement restored to 'on small bounded tasks' and tool confusion added as a keep case (verifier b43, log 6277: the study measured losses only on bounded tasks; the handoff cause was an unmeasured vendor claim); primary hub moved to the accepted work-split-across-agents, wasted-model-calls kept as also (missing-information also dropped, one also allowed)
- 2026-11-16 b51: refined with SWE-Edit; view-edit-helpers-cut-cost-raised-resolve (evidence+) and filtered-view-missed-relevant-lines (evidence-) attached; statement unchanged
- 2026-11-16 b51: refined with Scrouting; investigate-only-scout-handoff (technique) and scout-handoff-effect-not-significant (evidence-) attached; statement unchanged
- 2026-11-16 b52: evidence attached from the Cockroach Labs pipeline post; statement unchanged
- 2026-11-16 b54: refined with Willison's agentic engineering patterns; statement unchanged
- 2026-11-16 f-b47: refined with dori-superagent (verifier b47, log 6987: the b47 line was logged but never written); statement unchanged
- 2026-11-16 m-b51: Scrouting and SWE-Edit Implementations lines removed: each restated an item the b51 lane also stored as evidence here (investigate-only-scout-handoff, view-edit-helpers-cut-cost-raised-resolve); one outcome per item; statement unchanged
- 2026-11-16 b58: refined with the Anthropic red team property-based testing post; statement unchanged
- 2026-11-16 b58: refined with Anthropic's context engineering post; statement unchanged
- 2026-11-16 b60: refined with the HumanLayer context-engineering essays; statement unchanged
- 2026-11-16 b67: refined with the SICA paper; statement unchanged
- 2026-11-17 b72: refined with Claude Code agent teams docs; statement unchanged
- 2026-11-17 b72: refined with Claude Code agent teams docs; statement unchanged
- 2026-11-17 b73: refined with the "why are coding agents so dumb" post; statement unchanged
- 2026-11-17 b75: refined with FastContext; exploration-dominated-solver-tokens and same-model-explorer-raised-resolve attached; statement unchanged
- 2026-11-17 b76: refined with ProcCtrlBench; statement unchanged
- 2026-11-17 f-b72: verifier b72 (log 11110): agent-teams self-claim line moved to single-writer-agents; it says nothing about when splitting pays
- 2026-11-17 f-b73: verifier b73 (missed item): Lynch's serial-execution failure added; statement unchanged
- 2026-11-17 b81: refined with Cognition's SWE-grep post; bounded-read-only-search-subagent (technique), parallel-calls-cut-search-turns, retrieval-dominated-first-turn and fast-search-subagent-same-solves-less-time (evidence+) attached; statement unchanged
- 2026-11-17 b84: refined with Claim Plane; statement unchanged
- 2026-11-17 b88: refined with the Codeman repo; statement unchanged
- 2026-11-17 f-b84: Claim Plane line removed and static-admission-matched-serial attached as evidence+ instead (verifier b84, log 12820): the line carried a measured result already stored as that finding; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the compound-engineering plugin repo study
- 2026-11-17 b94: refined with the OpenSWE repo note; statement unchanged
- 2026-11-17 b101: refined with the OpenHands PR reviewer; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b103: refined with the MemGovern repo study; statement unchanged
- 2026-11-17 b110: refined with the operator-memory repo study; statement unchanged
- 2026-11-17 b111: refined with the aisa-group compaction fork repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the single-agent-loop-kit repo; statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b114: bound line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b115: refined with the CCPM repo study; statement unchanged
- 2026-11-17 b117: refined with the BMAD-METHOD repo study; statement unchanged
- 2026-11-17 b117: refined with the claudekit repo study; statement unchanged
- 2026-11-17 b118: refined with the pi-subagent-manager repo study; statement unchanged
- 2026-11-17 f-b114: single-agent-loop-kit planted-example line moved here from the dropped large-unneeded-read-justified-subagent (verifier b114, log 16051); statement unchanged
- 2026-11-17 b120: subagent-fresh-history-last-message-back (technique) attached from the Continue repo study; statement unchanged
- 2026-11-17 b121: Implementations line from the Cyrus repo study; statement unchanged
- 2026-11-17 b129: refined with the Harness2 repo study; statement unchanged
- 2026-11-17 b129: refined with the Elephant-Goldfish repo study; statement unchanged
- 2026-11-17 b131: Implementations line from the advanced-context-engineering repo study
- 2026-11-17 b131: Implementations line from the onlycodes repo study
- 2026-11-17 b133: refined with the eslint-plugin-boundaries repo study; statement unchanged
- 2026-11-17 f-b129: Implementations line from the Elephant-Goldfish repo study, moved from single-writer-agents (verifier b129, log 17907); statement unchanged
