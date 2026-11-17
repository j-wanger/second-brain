---
repo: aerovato__operator-memory
url: https://github.com/aerovato/operator-memory
commit: c535a558e16612ac82040360b00bb4a87ba108ee
studied: 2026-11-16
files_read: [README.md, docs/architecture.md, docs/comparison.md, .operator-shared/specs/preamble.md, packages/core/src/preamble.ts, packages/core/src/prompts/preamble.ts, packages/core/src/memory/frontmatter.ts, packages/opencode-v2/src/preamble.ts, packages/opencode-v2/src/index.ts, packages/claude-code/src/register.ts, packages/claude-code/hooks/hooks.json, packages/helper/src/lint.ts, .operator-shared/operator.md, .operator-shared/catalog.md, .operator-shared/specs/commands.md, .operator-shared/specs/reference/implementation.md, .operator-shared/specs/reference/guides.md, packages/claude-code/skills/index/SKILL.md, packages/claude-code/skills/project-init/SKILL.md, packages/claude-code/skills/user-init/SKILL.md, packages/helper/src/templates/project/setup.ts, packages/helper/src/templates/project/index-setup.ts, packages/core/src/templates/catalog.ts, packages/core/src/templates/project-index.ts, packages/core/src/templates/project-subindex.ts, packages/core/src/memory/load.ts, packages/core/src/memory/project.ts, packages/core/src/memory/common.ts, packages/helper/src/commands/index/lint.ts, packages/helper/src/commands/memory/check.ts, .operator-shared/guides/claude-code/injection.md, .operator-shared/guides/codex/context-facilities.md, .operator-shared/guides/kiro/injection.md, .operator-shared/specs/kiro/implementation.md, .operator-shared/specs/codex/implementation.md, .operator-shared/specs/claude-code/implementation.md, .operator-shared/guides/antigravity/injection.md, packages/helper/src/templates/kiro.ts, packages/helper/src/templates/user/setup.ts, docs/troubleshooting.md, .operator-shared/guides/pi/messaging.md, .operator-shared/guides/antigravity/delegation.md, packages/codex/src/hook.ts, packages/codex/hooks/hooks.json]
deepened: 2026-11-16
---
A memory plugin for coding-agent harnesses (Claude Code, Codex, OpenCode, Pi and others) that replaces retrieved memory snippets with an agent-maintained Markdown "brain" (instructions, catalogs, code indexes, specs) injected as a deterministic session preamble.

## Items

### 1. idea: Agent memory should be maintained documentation updated at its canonical source, not captured snippets retrieved by similarity, which surfaces an obsolete decision next to its replacement with nothing marking which is current
file: `docs/comparison.md`
> - **Memories are surfaced by similarity.** Similarity search ranks how close two snippets are in embedding space. That's it. An obsolete decision and its replacement rank side by side; the model gets both and guesses. Nothing in the system knows which is current.
file: `docs/comparison.md`
> - **Agents can't search for what they don't know.** A search tool requires the agent to recognize missing context and phrase a query that surfaces it. The agent doesn't know what it doesn't know.
file: `README.md`
> When project truth changes, the agent updates the canonical file instead of adding a RAG database record. For more details, see [Architecture](docs/architecture.md).

### 2. technique: A deterministic session preamble loads only guidance, partition instructions (least to most authoritative, so later wins), catalogs and the main code index; all other documents stay on disk, routed by catalog entries with a "Read If" condition
file: `packages/core/src/preamble.ts`
>     : `<operator-instructions>
> Operator instruction contents from least to most authoritative:
file: `packages/core/src/prompts/preamble.ts`
> - Use the catalog as an intelligent listing of your brain contents.
> - File bodies are not auto-attached. **Read cataloged files when their Read If matches the task.**
file: `docs/architecture.md`
> Everything else — specifications, plans, research, guides — stays on disk and is read deliberately when the task calls for it. Loading is deterministic: the same session start produces the same orientation, every time.

### 3. technique: Code index files must carry `description` and `read_if` frontmatter; the preamble lists every index path with those two fields but injects only the main index body, and flags invalid frontmatter for the agent to repair
file: `packages/core/src/preamble.ts`
>       lines.push(`${indent}Description: ${index.frontmatter.value.description}`);
>       lines.push(`${indent}Read If: ${index.frontmatter.value.readIf}`);
file: `packages/core/src/preamble.ts`
>         `${indent}Error: Invalid frontmatter. Action: Open ${root}/index/${index.path} and fix its description and read_if frontmatter.`,
file: `packages/core/src/memory/frontmatter.ts`
>         message: "Frontmatter requires string description and read_if fields",

### 4. technique: The preamble is rendered once per session and cached by session ID so the prompt prefix stays cacheable; brain edits during the session do not re-render it, and the next session loads the updated snapshot
file: `packages/opencode-v2/src/preamble.ts`
>   const cached = options.cache.get(options.sessionID);
>   if (cached !== undefined) return cached;
file: `.operator-shared/specs/preamble.md`
> The preamble gives the agent fixed Operator guidance and available durable Memory. Prefer a synthetic model-call contribution rendered once and held immutable for the session so its prefix remains cacheable.

### 5. technique: Fixed "core tenets" are placed after all memory files and before warnings, so the behavioral reminders sit closest to the first user turn
file: `packages/core/src/preamble.ts`
>   sections.push(PREAMBLE_TENETS);
>   for (const warning of warnings) {
>     sections.push(warning);
>   }
file: `.operator-shared/specs/preamble.md`
> Core tenets are fixed text injected after memory files and before warnings so they sit closer to the first user turn.

### 6. technique: If any memory partition fails to load, no memory is injected at all; a diagnostic replaces it, tells the agent to repair only reported failures without deleting content, and to ask the user for a fresh session rather than resume the task
file: `packages/core/src/preamble.ts`
>   if (!memory.shared.ok || !memory.user.ok || !memory.private.ok) {
>     return {
>       content: `${PREAMBLE_PROMPT}\n\n${renderLoadDiagnostic(memory)}`,
>       loaded: false,
>     };
>   }
file: `packages/core/src/preamble.ts`
> - When validation succeeds, tell the user that loading is repaired and ask them to start a new session and resubmit their original request so the complete preamble is loaded. Do not resume the original task in this diagnostic-only session.

### 7. technique: Spawned sub-agents receive the same memory preamble prepended to their prompt, not just the main session
file: `packages/claude-code/src/register.ts`
>   on("agent.spawn", async ($, event, next) => {
>     const text = await render($);
>     return next(text === null ? event : { ...event, prompt: text + event.prompt });
>   });

### 8. instance: Agent-written memory is restricted to what the code cannot show (contracts, invariants, decisions); no restating implementation, and changed truth is rewritten in place in the present tense rather than appended (unmeasured)
file: `packages/core/src/prompts/preamble.ts`
> As you work, record only what future sessions will need. **Do not document anything already evident from the code.** The brain holds big-picture contracts, analysis, meta-requirements, invariants, conventions, standards and more. Do not restate implementation or inventory artifacts the code already contains. Don't bloat documents with minor tweaks.
file: `packages/core/src/prompts/preamble.ts`
> - **Proactively update your brain.** When durable truth changes, rewrite its canonical home in the present tense (specs, knowledge, plans → delete/convert when done, product vision). No edit sprawl. Update naturally; state what is true now.

### 9. idea: Context injected by an outgoing model-boundary transform, outside persisted history, reapplies itself after retries, tool turns and compaction and stays byte-stable; context persisted into history must instead be re-rendered at session start, after compaction and at subagent start
file: `.operator-shared/specs/reference/implementation.md`
> - Transform pathway (preferred): an outgoing model-boundary context transform — a prepended synthetic user message or an appended system part — applied outside persisted history. It automatically reapplies after retries, tool turns, and compaction. Render lazily once per session, coalesce concurrent first renders, and cache the complete result so every call is byte-stable. Reference bindings: OpenCode V2, Pi.
> - Persisted-context pathway (fully accepted): lifecycle-hook output persisted into the conversation as developer context at session start, after compaction, and at subagent start. Each event renders current memory again, so later renders can reflect Brain changes made mid-session. This remains acceptable even if a non-persisted seam also exists; choose the pathway that fits the harness. Reference binding: Codex.

### 10. technique: The Codex hook re-injects memory on startup, clear and compact (not resume or fork, whose history already holds it) and, when rendering fails or is empty, returns continue:false with a user-visible message so the session does not run without memory
file: `packages/codex/src/hook.ts`
> const SESSION_SOURCES: ReadonlySet<string> = new Set(["startup", "clear", "compact"]);
file: `packages/codex/src/hook.ts`
>   if (result.error !== undefined || result.status !== 0 || result.stdout.length === 0) fail();
file: `packages/codex/src/hook.ts`
>   process.stdout.write(JSON.stringify({ continue: false, systemMessage: FAILURE_MESSAGE }));
file: `.operator-shared/specs/reference/implementation.md`
> - An unexpected resolution failure must block the model call when the harness allows it (`ctx.abort`, hook `continue: false`). No fallback preamble reaches the model.
> - Where blocking is impossible, typically delegated subagents, proceed without injection and surface the failure visibly.

### 11. finding: Claude Code caps SessionStart additionalContext and plain hook stdout at 10,000 characters, replacing longer output with a file path plus a 2,000-character preview that Claude is not asked to read; a 36,009-character prompt.compose section arrived intact
file: `.operator-shared/guides/claude-code/injection.md`
> `additionalContext`, `systemMessage`, `initialUserMessage`, and plain stdout are each capped at 10,000 characters. Over the limit, Claude Code replaces the string with a file path plus a 2,000-character preview, and does not ask Claude to read the file. There is no setting to raise it.
file: `.operator-shared/guides/claude-code/injection.md`
> - No documented size cap on section text. The mods limits table caps hook time (10s own execution, excluding time inside mods API calls such as `$.process.run`, which itself allows 30s default / 10min max), UI `Text` children (10k), and `$.fs` (4 MiB) — nothing for prompt sections. Live-verified: a 36,009-character `session`-scoped section arrived fully intact, quoted verbatim from deep inside, no truncation
limits: the cap is from live docs (October 2026); the 36,009-character result is one live verification; the binding targets Claude Code `v2.1.287+`

### 12. finding: Context a harness injects into the parent often does not reach subagents: Claude Code subagent prompts miss compose-appended sections, Kiro's delegated built-in agents got no parent hook output (but did inherit always-included steering), and Antigravity's dynamic agents ran without the workspace hook
file: `.operator-shared/guides/claude-code/injection.md`
> - Subagent coverage of `prompt.compose`: **live-disproved (v2.1.287)** — subagent system prompts are assembled from the agent definition, not the session compose pipeline. A foreground `Task` subagent cannot see compose-appended sections; background agents fire no compose at all; `PromptComposeInput` carries no `agentId`. Subagent injection uses the mod `agent.spawn` prompt rewrite (see [`mods.md`](./mods.md)); `SubagentStart` `additionalContext` is the recorded fallback
file: `.operator-shared/guides/kiro/injection.md`
> - Delegated built-in agents (`general-task-execution`, `context-gatherer`) receive no parent hook output: neither event fired for them, they performed no reads, and the event log contained only parent executions.
> - Always-included steering is inherited: both delegated agents reproduced a steering token.
file: `.operator-shared/guides/antigravity/delegation.md`
> Fully specified dynamic agents lack the workspace-plugin hook in the tested CLI `1.3.3` pathway, even with inherited model/workspace. They start without the injected marker and can successfully report that absence to the parent. This is a native host coverage limitation, not merely an incomplete-definition error. Do not conceal it with invented parameters or claim universal coverage from ordinary-agent success.
limits: one harness version each (Claude Code v2.1.287; Kiro CLI binary `2.27.1` on the V3 engine with model `deepseek-3.2`; Antigravity CLI `1.3.3` workspace-plugin hooks); the Kiro guide says the results "establish behavior of the tested runtime only, not of every hook type, version, or surface"

### 13. technique: Where no hook reaches subagents, an always-included steering file tells any agent that does not see the wrapped preamble to run the render command itself once, stop and report if it fails, and skip it when the preamble is already present
file: `packages/helper/src/templates/kiro.ts`
> Operator Memory is installed for Kiro. If you do not see Operator's preamble guidance above wrapped within \`<operator-guidance>\`, manually run the \`operator-helper preamble\` command once from the workspace root and follow all instructions from the command output. If the command fails, report to the user and stop. Do not run if the preamble is already available.
file: `.operator-shared/specs/kiro/implementation.md`
> - Subagent loading is agent-driven through inherited steering, rather than automatic lifecycle injection. It depends on the agent following the instructions and being able to execute Helper. Each manual invocation renders memory for that workspace at invocation time.

### 14. finding: In Antigravity, automatic compaction replaced a 103,723-byte injected user-message preamble with a 13,037-byte checkpoint, and the first model call after compaction lacked the full preamble; re-injecting it once per new CHECKPOINT step restored it for later calls
file: `.operator-shared/guides/antigravity/injection.md`
> - Actual compaction: a 103,723-byte preamble produced a 13,037-byte incomplete checkpoint at step `16`. PreInvocation saw no checkpoint; PostInvocation saw checkpoint `16` and completed response `17`. Complete restoration appeared at step `32`; response `35` received the missing tail, and an ordinary later callback did not repeat restoration.
file: `.operator-shared/guides/antigravity/injection.md`
> **The first model invocation after automatic compaction can lack the complete preamble.** At the observed boundary, PreInvocation ran before the checkpoint existed, and PostInvocation saw it only after the compacted model response had completed. That response may include tool calls. No native PostCompact-before-model seam is documented.
file: `.operator-shared/guides/antigravity/injection.md`
> - Sonnet generated the actual checkpoint; Gemini completed restoration/receipt checks. Terminal quota errors prevented a clean end-to-end success claim, although byte-complete restoration and subsequent receipt are established. An earlier restoration attempt was invalid because the fixture exited before flushing stdout; it is not evidence of a native payload limit. Large hook responses must finish writing before process exit.
limits: Antigravity CLI `1.3.3`; one compaction run; quota errors prevented a clean end-to-end success claim; an earlier attempt was invalid

### 15. finding: Antigravity truncated one 144,029-byte "ephemeral" hook message to a 49,152-byte prefix but kept the same payload in full as a user message; ephemeral content injected once was gone on later turns, and injecting it raised input-token increments from about 12 Ki to 40 Ki
file: `.operator-shared/guides/antigravity/injection.md`
> - Single-message comparison: 144,029 emitted ephemeral bytes became a 49,152-byte prefix plus notices, 49,311 stored bytes; the tail disappeared. Identical user-message output preserved all payload bytes and its tail. Real 18,904-byte Helper output was unchanged in either format. Comparisons refer to payload content, not equality to the entire native user wrapper or captured provider requests.
> - Chunking: three 40,960-byte ephemeral strings had matching emitted/stored SHA-256 hashes; Gemini 3.8 Flash returned all three random tails. Accounting remained one user turn.
> - Lifetime: once-injected chunks were unavailable for distinct unreported identifiers on two later user turns in the same process. No earlier-answer/history leakage or compaction occurred. An identical reinjection control returned all six identifiers. Native cumulative input-token increments were approximately 12 Ki without injection versus 40 Ki with it. This is combined behavioral/usage evidence, not provider-wire capture.
limits: Linux ARM64 CLI `1.3.1`/`1.3.3`, "not guarantees for every surface or arbitrary payload size"; Gemini 3.8 Flash; two later user turns; "combined behavioral/usage evidence, not provider-wire capture"

### 16. technique: Index building scales by size: under about 150 files the main agent indexes alone; larger codebases get one subagent per subindex, each given a fixed prompt that pastes the required document shape (subagents may lack the preamble) and forbids editing other files, then the main agent writes the top index and runs a linter
file: `packages/helper/src/templates/project/index-setup.ts`
>    - Small/medium codebase (under ~150 files) **or** no subindexes → Explore project and write everything yourself (no subagents)
>    - Large codebase **and** subindexes → spawn one general subagent per subindex using the **Subagent prompt** below; after all subindexes are written, read subindex results and fill main \`index/index.md\`
file: `packages/helper/src/templates/project/index-setup.ts`
> - Paste the fixed preamble subindex required shape and rules into the prompt (subagents may not have the full preamble)
file: `packages/helper/src/templates/project/index-setup.ts`
> You are responsible for filling one Operator Project Index subindex. Do not edit any other index file, operator.md, catalog.md, or brain content.
file: `packages/helper/src/templates/project/index-setup.ts`
> - Run \`operator-helper index lint\` and fix reported issues

### 17. technique: The setup-interview prompt limits what the agent asks: only questions whose answers change the result and on which users differ, always a Skip choice with skipped topics left unfilled rather than defaulted, at most 8 questions and 6 choices per batch and 5 free-response questions
file: `packages/helper/src/templates/user/setup.ts`
> - Group questions together and ask multiple at once to reduce response overhead. Limit to 8 questions at once. Present as many reasonable choices as possible, but limit to 6. If users are unsatisfied with choices, they may always attach their own.
> - When free response is required, ask naturally instead and let the user answer in their own words instead of via the \`question\` tool. Prefer to group and ask a maximum of 5 free response questions together at a time.
> - Include a clear \`Skip\` or \`Leave unfilled\` choice where appropriate. When the user skips a question, leave that topic unfilled; do not infer an answer or add a default.
> - Ask only questions whose answers would materially change the resulting instructions and for which reasonable users may prefer different outcomes.

### 18. instance: Existing agent instruction files (AGENTS.md, CLAUDE.md) are merged into the one always-injected instruction file, and the agent recommends deleting the originals so there are no competing sources of truth (unmeasured)
file: `packages/helper/src/templates/project/setup.ts`
> If the user provides existing instructions: read the instruction files or style guides and merge with \`operator.md\`. Ask the user if they wish to remove the instructions files; \`operator.md\` is always injected and replaces these instructions. Removal is strongly suggested to avoid creating competing sources of truth. Clarify which source remains authoritative when necessary.

### 19. instance: Deterministic work lives in a CLI helper whose output becomes the agent's working context, judgment work lives in phased guides that CLI emits, harness commands only hand the agent instructions, and each setup command is best started in a new conversation for clean context (unmeasured)
file: `.operator-shared/specs/commands.md`
> Agent-assisted configuration of User Instructions, the Project Brain, and the Project Index. Deterministic work lives in `operator-helper`; phased agent work lives in emitted guides; harness commands orchestrate both.
file: `.operator-shared/specs/commands.md`
> Every maintained harness exposes these commands with the same intent and, where supported, the same names. Concrete bindings document unavoidable naming differences. Execution stays in the current conversation; Operator never switches sessions automatically. User guidance should recommend starting each command in a new conversation so the agent can focus on setup or indexing with clean working context. This is workflow guidance, not a requirement to refresh the preamble after agent-authored changes.
file: `.operator-shared/specs/commands.md`
> Helper output is agent working context, not reproduced or specially formatted for the user. Setup commands remain dedicated harness commands wherever supported; Codex uses explicitly invoked skills because it cannot register such commands.

### 20. instance: Reference guides written for implementing agents follow rules: source code outranks docs, every claim is labeled documented, verified (surface, version, date) or unestablished, limits sit inline next to the fact, and each fact has one home (unmeasured)
file: `.operator-shared/specs/reference/guides.md`
> - When harness source code is available, use it. Cloned source is the strongest verification form — stronger than documentation or release notes — and cited file paths from `reference/<repo-name>/` anchor claims to real code. Verify documented claims against source where possible; when documentation and source disagree, source wins and the discrepancy is recorded.
file: `.operator-shared/specs/reference/guides.md`
> - Lead with bounded facts and inline constraints, for example "tested at 120 KiB on CLI 1.3.3" or "provider placement unverified". Never bury a limitation in an appendix.
> - `Verification Notes` at the end is the only home for methodology, payloads, step indices, and test narrative; conclusions live in the body.
> - Label claim strength: documented, verified (surface, version, date), or unestablished.
> - Cross-reference between guides with anchored links instead of restating a fact; one fact, one home.

### 21. instance: Codex budgets context it loads by default: skills contribute only metadata until selected, within 2% of the context window or 8,000 characters; combined AGENTS.md instructions stop at 32 KiB; the first 512 characters of MCP server instructions should stand alone (unmeasured)
file: `.operator-shared/guides/codex/context-facilities.md`
> Skills initially contribute metadata rather than their complete instruction body. The full body loads only when explicitly or implicitly selected. Skill discovery has a bounded context budget: by default, at most 2% of the model context window, or 8,000 characters when the context size is unknown.
file: `.operator-shared/guides/codex/context-facilities.md`
> Codex skips empty files. Combined project instructions stop at `project_doc_max_bytes`, which defaults to 32 KiB. `project_doc_fallback_filenames` adds alternate names to per-directory discovery.
file: `.operator-shared/guides/codex/context-facilities.md`
> Codex reads the MCP initialization `instructions` field as server-wide guidance alongside that server's tools. OpenAI recommends keeping the first 512 characters self-contained for tool-selection decisions.
