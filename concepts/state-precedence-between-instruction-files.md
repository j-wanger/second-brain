---
name: Instruction files loaded together need a stated precedence
aliases: [stacked instruction files, instruction conflicts, file precedence]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: memory-fit-for-use, type: overlaps, why: "both choose among stored guidance that disagrees; this covers instruction files loaded at once, with the winner fixed by a stated rank instead of by fitness for the query"}
---
When instruction files, or an instruction file and the existing code, can conflict, state which wins. Files concatenated with no stated precedence leave the agent to pick either rule arbitrarily; against the code, it obeys the file.

## Implementations
- sources/repos/WenJing95__stale-docs-data.md: the paper's data repo holds the 39-token user-level sentence (follow the existing code when docs disagree, report each inconsistency) and the per-run results behind it
- bound: notes/items/arxiv-org-abs-2610-30571.md: a code-wins sentence was tested only where the file is stale; in a planned migration, where the file is right and the code legacy, it may push agents the wrong way (untested)
- notes/items/docs-claude-com-en-docs-claude-code-memory.md: instruction files from several levels are concatenated without resolving conflicts, and the docs say the agent may pick one arbitrarily; an audit command looks for contradictory instructions (vendor statement, unmeasured; the case to avoid)
- notes/items/gh-openclaw-openclaw.md: bootstrap files are sorted by a fixed rank map, each with a one-line role statement saying what overrides it (unmeasured)
- notes/items/gh-anthropics-claude-code-issues-89733.md: a rule findable in context is not one obeyed, and a compaction summary saying a past agreement can outrank the live rule (a commenter's warning, unmeasured)
- notes/items/arxiv-org-abs-2610-38244.md: to depart from existing code, a rule states the new intent's priority and what it overrides; agents otherwise copy the code (rule harness-loaded, discovery untested)
- notes/items/liao-gg-blog-agents-dont-need-memory.md: three doc partitions (user, private project, shared committed) with a stated conflict order, private over user over shared
- notes/items/arxiv-org-abs-2602-14690.md: the census authors warn that layered context files risk redundant or conflicting instructions; 497 pointer pairs link files, CLAUDE.md pointing to AGENTS.md 301 times (unmeasured)
- +15 more like these: sources/repos/BoundaryML__baml.md; sources/repos/Piebald-AI__claude-code-system-prompts.md; sources/repos/aerovato__operator-memory.md; sources/repos/agentsmd__agents.md.md; sources/repos/aisa-group__compaction.md; sources/repos/anthropics__oncall-kit.md; sources/repos/chchenhui__frugalevo.md; sources/repos/daaain__claude-code-log.md; sources/repos/gabeorlanski__scb-check.md; sources/repos/humanlayer__humanlayer.md; sources/repos/langchain-ai__open-swe.md; sources/repos/openai__codex.md; sources/repos/openai__openai-agents-python.md; sources/repos/uber__submitqueue.md
- sources/repos/BoundaryML__baml.md: a handoff ranks its specs by precedence and lets code beat docs on current behaviour (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: memory consolidation lets the checked-in instruction file win over a conflicting memory and flags a newer contradicting memory for the user instead of editing the file; 'the user corrected me' does not prove recency (unmeasured)
- sources/repos/aerovato__operator-memory.md: setup merges existing AGENTS.md or CLAUDE.md into the one always-injected file and suggests removing the originals to avoid competing sources of truth (unmeasured)
- sources/repos/agentsmd__agents.md.md: the convention states precedence: the instruction file nearest the edited file wins, and explicit user chat prompts override every file; one repository held 88 nested files (unmeasured)
- sources/repos/aisa-group__compaction.md: only the first project-level instruction file found walking up loads, not every ancestor's; nearer files above a file the agent reads attach once per message (unmeasured)
- sources/repos/anthropics__oncall-kit.md: the on-call agent re-reads its policy and lessons files from disk at the start of every investigation; when channel memory and the files disagree, the files win and the agent says so (unmeasured)
- sources/repos/chchenhui__frugalevo.md: FrugalEvo quotes the task's system prompt as JSON background in the strategy call and states that its output-format rules apply to implementation calls, not this one (unmeasured)
- sources/repos/daaain__claude-code-log.md: CLAUDE.md states that code outranks the agent-facing architecture docs (if they disagree, the doc is wrong) and asks for the doc update in the same commit (unmeasured)
- sources/repos/gabeorlanski__scb-check.md: the root AGENTS.md says each layer's own AGENTS.md wins over anything inferred from surrounding code, and docs change in the same commit as behaviour (unmeasured)
- sources/repos/humanlayer__humanlayer.md: in shared sessions each person's turn is wrapped in an attributed block, and a system-prompt contract says the later block wins on conflict and to name whose instruction was followed; an offline eval checks it (unmeasured)
- sources/repos/langchain-ai__open-swe.md: after each file read, ancestor AGENTS.md files are appended to the result shallowest to deepest, size-capped, with a reminder that more deeply nested instructions take precedence (unmeasured)
- sources/repos/langchain-ai__open-swe.md: a stated authority order puts repository AGENTS.md above repository, environment and sender-level instructions; repository instructions are fixed per thread while each sender's are re-read per message (unmeasured)
- sources/repos/openai__codex.md: instruction files are concatenated from project root down to the working directory in that order, capped at 32 * 1024 bytes by default, and not loaded for untrusted projects (unmeasured)
- sources/repos/openai__openai-agents-python.md: the default sandbox coding prompt says more deeply nested AGENTS.md files win on a conflict (unmeasured)
- sources/repos/uber__submitqueue.md: AGENTS.md is the source of truth and the reviewer is told CLAUDE.md is a copy not to read separately, so only one file's rules load (unmeasured)

## History
- 2026-11-16 f-b31: created (verifier b31, logs 4039 and 4165): the b31 store_gap said no idea covers conflicting instructions; the Claude Code memory line moved here from memory-fit-for-use and the OpenClaw rank-order entry from content-keeps-its-trust-tier
- 2026-11-16 b44: refined with Claude Code issue 89733; statement unchanged
- 2026-11-16 b43: refined with ChromiumOS repohooks; statement unchanged
- 2026-11-16 m-b43: History blocks from two lanes joined after the union merge; the other lane's line moved back up to its section
- 2026-11-16 f-b43: repohooks line removed (verifier b43, log 6275): a lint hook's per-directory config never enters an agent's context; statement unchanged
- 2026-11-16 b52: stale-file-beat-code, code-wins-sentence-fixed-stale-docs and report-each-doc-code-inconsistency attached, bound added, from the stale instruction files paper; widening proposed; statement unchanged
- 2026-11-16 b52: refined with the precedent-or-intent paper; three findings attached; statement unchanged
- 2026-11-16 b61: refined with Liao's agent-memory post; statement unchanged
- 2026-11-17 b80: refined with the agent-configuration census; statement unchanged
- 2026-11-17 b81: repos-keep-several-instruction-formats (evidence+) and instruction-file-pairs-mostly-agree (evidence+ and evidence-) attached from the instruction-file template study; statement unchanged
- 2026-11-17 b90: refined with the BAML repo; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 b108: Implementations line from the stale-docs data repo
- 2026-11-17 b110: refined with the operator-memory repo study; statement unchanged
- 2026-11-17 b111: refined with the AGENTS.md spec site study; statement unchanged
- 2026-11-17 b111: refined with the aisa-group compaction fork repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the oncall-kit repo; statement unchanged
- 2026-11-17 b118: refined with the FrugalEvo repo; statement unchanged
- 2026-11-17 b121: Implementations line from the claude-code-log repo study; statement unchanged
- 2026-11-17 b126: refined; Implementations line from the scb-check repo study
- 2026-11-17 f-b121: verifier b121 (log 16874): claude-code-log line moved to derived-knowledge-checkable-against-origin; code outranking docs derived from it is not precedence between loaded instruction files; statement unchanged
- 2026-11-17 b131: Implementations line from the HumanLayer monorepo study
- 2026-11-18 b135: refined with the cc-safety-net repo study; statement unchanged
- 2026-11-18 b137: refined with the open-swe repo study (nested AGENTS.md); statement unchanged
- 2026-11-18 b137: refined with the open-swe repo study (authority order); statement unchanged
- 2026-11-18 b146: refined with the OpenAI Codex repo study; statement unchanged
- 2026-11-18 b146: refined with the OpenAI Agents SDK repo study; statement unchanged
- 2026-11-18 b161: refined with the SubmitQueue repo note; statement unchanged
- 2026-11-18 f-b135: kenryu42__cc-safety-net line removed (verifier b135, log 18600): a code guard merging user and project policy files is not instruction files loaded into one context (precedent f-b121)
- 2026-11-16 p: owner accepted proposal state-precedence-between-instruction-files@b52; statement replaced
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-23 b177: judge-rubric-scale-beat-system-prompt (mixed) attached from agent-eval-harness; statement unchanged
- 2026-11-23 b180: embedded-patterns-overrode-schema-instruction (evidence+) attached from OpenSpec (removal lens); statement unchanged
