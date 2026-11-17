---
repo: parcadei__Continuous-Claude-v3
url: https://github.com/parcadei/Continuous-Claude-v3
commit: d07ff4b06b62f43771bc0c927d0211b734d6149e
studied: 2026-11-16
files_read: [README.md, docs/TLDR.md, docs/skill-activation.md, docs/tools/memory.md, .claude/hooks/src/skill-activation-prompt.ts, .claude/hooks/src/tldr-read-enforcer.ts, .claude/hooks/src/compiler-in-the-loop.ts, .claude/hooks/src/memory-awareness.ts, .claude/hooks/src/pre-compact-continuity.ts, .claude/hooks/src/transcript-parser.ts, .claude/hooks/src/file-claims.ts, .claude/rules/claim-verification.md, .claude/skills/agent-context-isolation/SKILL.md, .claude/skills/no-task-output/SKILL.md, .claude/agents/memory-extractor.md, opc/scripts/core/memory_daemon.py, docs/ARCHITECTURE.md, docs/MULTI-SESSION-ARCHITECTURE.md, opc/scripts/agent_system_prompt.md, opc/scripts/braintrust_analyze.py, opc/scripts/claude_spawn.py, .claude/rules/dynamic-recall.md, .claude/rules/proactive-delegation.md, .claude/rules/destructive-commands.md, .claude/rules/agent-model-selection.md, .claude/rules/no-haiku.md, .claude/rules/proactive-memory-disclosure.md, .claude/rules/use-scout-not-explore.md, .claude/hooks/src/tldr-context-inject.ts, .claude/hooks/src/smart-search-router.ts, .claude/hooks/src/edit-context-inject.ts, .claude/hooks/src/post-edit-diagnostics.ts, .claude/hooks/src/session-outcome.ts, .claude/hooks/src/session-start-continuity.ts, .claude/hooks/src/handoff-index.ts, .claude/hooks/src/pre-tool-use-broadcast.ts, .claude/hooks/src/skill-validation-prompt.ts, .claude/hooks/src/shared/erotetic-termination.ts, .claude/hooks/src/arch-context-inject.ts, .claude/hooks/src/impact-refactor.ts, .claude/hooks/src/patterns/generator-critic.ts, .claude/skills/compound-learnings/SKILL.md, .claude/skills/premortem/SKILL.md, .claude/skills/create_handoff/SKILL.md, .claude/skills/parallel-agent-contracts/SKILL.md, .claude/skills/observe-before-editing/SKILL.md, .claude/skills/completion-check/SKILL.md, .claude/skills/no-polling-agents/SKILL.md, .claude/skills/background-agent-pings/SKILL.md, .claude/skills/idempotent-redundancy/SKILL.md, .claude/skills/explicit-identity/SKILL.md, .claude/skills/index-at-creation/SKILL.md, .claude/skills/mot/SKILL.md, .claude/agents/session-analyst.md, .claude/agents/critic.md]
deepened: 2026-11-16
---
A Claude Code harness of hooks, skills, sub-agents and a Postgres/SQLite store that aims to keep state across compaction and sessions: YAML handoffs before compaction, a daemon that mines finished sessions for learnings, prompt-time memory and skill hints, and a code-structure tool (TLDR) that replaces whole-file reads.

## Items

### 1. finding: Structured code context (AST, call graph) instead of raw file reads cut tokens from 187,760 to 21,580 (89%) across four scenarios; per scenario 22% for one file, 99% for a function plus callees (21,271 to 175), 89% overview, 95% deep call chain.
file: `docs/TLDR.md`
> | Scenario | Raw Tokens | TLDR Tokens | Savings |
> |----------|------------|-------------|---------|
> | Single file analysis | 9,114 | 7,074 | 22% |
> | Function + callees | 21,271 | 175 | **99%** |
> | Codebase overview (26 files) | 103,901 | 11,664 | 89% |
> | Deep call chain (7 files) | 53,474 | 2,667 | 95% |
> | **Total** | **187,760** | **21,580** | **89%** |
file: `docs/TLDR.md`
> **Important caveats:**
> - "Raw" assumes reading entire files. In practice, you might grep + read specific sections, which would be somewhere between raw and TLDR.
> - Scenarios are chosen to represent real use cases (understanding a function, getting codebase overview), not to maximize savings.
> - The 99% savings on "function context" is real but represents the best case (call graph navigation).
limits: one project (the tool's own source, 26 Python files); counted with tiktoken cl100k_base, which the doc wrongly calls "Claude's tokenizer"; baseline is whole-file reads, not grep plus partial reads; measures tokens only, not task success. Other docs and the hook claim 95% or 85%, not the measured 89%.

### 2. technique: Read interception: a PreToolUse hook denies whole-file reads of code files of 3000 bytes or more and returns structured AST/call-graph context in the denial reason, while letting through reads with offset or limit under 100 lines.
file: `.claude/hooks/src/tldr-read-enforcer.ts`
>   // If requesting specific lines (offset/limit), allow - they know what they want
>   if (input.tool_input.offset || (input.tool_input.limit && input.tool_input.limit < 100)) {
file: `.claude/hooks/src/tldr-read-enforcer.ts`
>     if (stats.size < 3000) {  // ~100 lines
file: `.claude/hooks/src/tldr-read-enforcer.ts`
>       permissionDecision: 'deny',

### 3. technique: Tiered context-pressure nudges: a prompt-submit hook reads the status line's context percentage and injects a notice at 70%, a warning at 80% and a "handoff now" message at 90%. Docs say 90% blocks; the code only prints.
file: `.claude/hooks/src/skill-activation-prompt.ts`
>                 if (pct >= 90) {
>                     contextWarning = '\n' +
>                         '='.repeat(50) + '\n' +
>                         '  CONTEXT CRITICAL: ' + pct + '%\n' +
>                         '  Run /create_handoff NOW before auto-compact!\n' +
file: `.claude/hooks/src/skill-activation-prompt.ts`
>                 } else if (pct >= 80) {
file: `.claude/hooks/src/skill-activation-prompt.ts`
>                 } else if (pct >= 70) {
file: `docs/skill-activation.md`
> The system knows when you're 90% through context and **blocks** to require a handoff. Guardrails prevent state loss.

### 4. technique: Pre-compaction handoff: on auto-compact a hook parses the transcript and writes a YAML handoff (goal, current in-progress todo, done items) for the next session to load, instead of relying on the compaction summary.
file: `.claude/hooks/src/pre-compact-continuity.ts`
>   if (input.trigger === 'auto') {
>     // Auto-compact: Use transcript parser to generate full handoff
file: `.claude/hooks/src/transcript-parser.ts`
>   const currentTask = inProgress[0]?.content || pending[0]?.content || 'Continue from auto-compact';

### 5. technique: Post-session memory extraction: a daemon finds sessions with heartbeats stale for 300 s, and launches at most 2 headless `claude -p` Sonnet runs (15 turns) that mine thinking blocks for learnings into a store, run with permissions skipped.
file: `opc/scripts/core/memory_daemon.py`
> STALE_THRESHOLD = 300  # 5 minutes in seconds
> MAX_CONCURRENT_EXTRACTIONS = 2  # Limit concurrent headless claude processes
file: `opc/scripts/core/memory_daemon.py`
>                 "claude", "-p",
>                 "--model", "sonnet",  # Better extraction quality
>                 "--dangerously-skip-permissions",
>                 "--max-turns", "15",
file: `.claude/agents/memory-extractor.md`
> You extract **perception changes** from Claude Code session transcripts - the "aha moments" where understanding shifts.

### 6. technique: Prompt-time memory recall: a prompt-submit hook strips meta-phrases to get the intent, searches stored learnings (top 3, 5 s timeout) and injects 120-char previews as context. Docs describe hybrid vector search; the hook uses text-only search.
file: `.claude/hooks/src/memory-awareness.ts`
>     '--k', '3',
>     '--json',
>     '--text-only'  // Fast text search for hints
file: `.claude/hooks/src/memory-awareness.ts`
>     timeout: 5000  // 5s timeout for fast check
file: `.claude/hooks/src/memory-awareness.ts`
>         .slice(0, 120);
file: `.claude/hooks/src/memory-awareness.ts`
>  * 2. Semantic search using hybrid RRF (text + vector)

### 7. technique: Learnings are stored in typed slots (what worked, what failed, decisions, patterns) rather than free text, so recall can separate pitfalls from successes.
file: `docs/tools/memory.md`
>     content TEXT NOT NULL,           -- Combined learning text
>     worked TEXT,                      -- What succeeded
>     failed TEXT,                      -- What to avoid
>     decisions TEXT,                   -- Choices and rationale
>     patterns TEXT,                    -- Reusable techniques

### 8. technique: Cross-session file claims: before an Edit a hook checks a shared database for another session's claim on the file and warns but allows; otherwise it claims the file.
file: `.claude/hooks/src/file-claims.ts`
>   if (claimCheck.claimed) {
>     // File is being edited by another session - warn but allow
file: `.claude/hooks/src/file-claims.ts`
>     claimFile(filePath, project, sessionId);

### 9. technique: Compiler in the loop: after a Lean file is written a hook runs the compiler, asks a local prover model for tactic hints, and feeds errors back, saving them for a Stop hook.
file: `.claude/hooks/src/compiler-in-the-loop.ts`
>  * - Runs Lean compiler on written files
>  * - Calls Goedel-Prover-V2-8B via LMStudio for tactic suggestions
>  * - Stores errors in state file for Stop hook
>  * - Provides compiler feedback + AI suggestions to Claude

### 10. finding: The authors report an 80% false claim rate when an agent trusted grep hits without reading files, and made a rule: mark claims verified, inferred or uncertain and read before asserting.
file: `.claude/rules/claim-verification.md`
> **LESSON LEARNED:** An 80% false claim rate occurred when grep results were trusted without reading files.
limits: none stated (no sample size, task or model given; an anecdote turned into a rule).

### 11. instance: Keep sub-agent transcripts out of the main context: the harness bans pulling full sub-agent output (70k+ tokens) into context, but its two skills disagree on the fix (background agents writing to files vs synchronous agents returning a summary) (unmeasured).
file: `.claude/skills/agent-context-isolation/SKILL.md`
> TaskOutput returns the full agent transcript. Always use file-based coordination instead.
file: `.claude/skills/no-task-output/SKILL.md`
> TaskOutput floods the main context window with agent transcripts (70k+ tokens).
file: `.claude/skills/no-task-output/SKILL.md`
> NEVER use `TaskOutput` tool. Use `Task` tool with synchronous mode instead.

### 12. idea: Prefer clearing and reloading saved state over compaction ("compound, don't compact"): pull learnings and a handoff out, then start a fresh context.
file: `README.md`
> **The mantra: Compound, don't compact.** Extract learnings automatically, then start fresh with full context.

### 13. instance: Prompt-time skill routing by keyword and regex intent patterns, with ambiguous keywords ("test", "plan") flagged for the model to check first; claims 80% fewer false positives and "zero tokens", neither backed by a measurement in the repo (unmeasured).
file: `docs/skill-activation.md`
> This reduces false positives by 80% compared to naive keyword matching.
file: `docs/skill-activation.md`
> This happens in **~50ms** and costs **zero tokens** (pre-prompt injection).

### 14. technique: Sub-agent prompt enrichment: a PreToolUse hook on Task picks code-analysis layers by intent regex (data flow, slicing, complexity, structure, debug), fetches context for up to 3 symbols named in the prompt, and rewrites the sub-agent prompt via updatedInput.
file: `.claude/hooks/src/tldr-context-inject.ts`
>   // Skip if already has TLDR context
file: `.claude/hooks/src/tldr-context-inject.ts`
>   for (const entryPoint of entryPoints.slice(0, 3)) {
file: `.claude/hooks/src/tldr-context-inject.ts`
>       updatedInput: {
>         ...input.tool_input,
>         prompt: enhancedPrompt,
>       }

### 15. technique: Search interception: a PreToolUse hook denies every Grep call, classifies the pattern as literal, structural or semantic, redirects the first two to other tools, and for semantic queries runs a semantic search itself and returns the hits inside the denial reason.
file: `.claude/hooks/src/smart-search-router.ts`
>   const queryType = classifyQuery(pattern);
file: `.claude/hooks/src/smart-search-router.ts`
>   // SEMANTIC: Actually run semantic search via daemon
file: `.claude/hooks/src/smart-search-router.ts`
>     reason = `🧠 **Semantic Search Results** (via TLDR daemon):

### 16. technique: Edit-time context on both sides: before an Edit a hook injects the file's skeleton (at most 8 imports, 10 classes, 12 functions); after an Edit or Write on Python a hook injects type and lint errors, at most 5 plus a count of the rest, and says nothing when clean.
file: `.claude/hooks/src/edit-context-inject.ts`
>     const importModules = imports.slice(0, 8).map(i => i.module);
file: `.claude/hooks/src/edit-context-inject.ts`
>     const classNames = extract.classes.map(c => c.name).slice(0, 10);
file: `.claude/hooks/src/edit-context-inject.ts`
>     const funcSummaries = extract.functions.slice(0, 12).map(f => {
file: `.claude/hooks/src/post-edit-diagnostics.ts`
>     // No errors - silent success
file: `.claude/hooks/src/post-edit-diagnostics.ts`
>     // Show up to 5 error previews
>     const maxPreviews = 5;

### 17. technique: Outcome-labelled precedent: handoffs carry a user-chosen outcome (SUCCEEDED, PARTIAL_PLUS, PARTIAL_MINUS, FAILED); a plan judge retrieves 3 similar succeeded, 2 failed and 1 partial-minus handoffs and fails a plan that repeats past failures. Unmarked outcomes are listed at session start.
file: `opc/scripts/braintrust_analyze.py`
>     succeeded = search_handoffs(conn, search_query, outcome="SUCCEEDED", limit=3)
>     failed = search_handoffs(conn, search_query, outcome="FAILED", limit=2)
>     # Also check PARTIAL failures for cautionary patterns
>     partial_minus = search_handoffs(conn, search_query, outcome="PARTIAL_MINUS", limit=1)
file: `opc/scripts/braintrust_analyze.py`
> PASS if plan addresses patterns that caused past failures.
> FAIL if plan repeats mistakes from similar failed work."""
file: `.claude/skills/create_handoff/SKILL.md`
> **IMPORTANT:** Before responding to the user, you MUST ask about the session outcome.
file: `.claude/hooks/src/session-start-continuity.ts`
>               additionalContext += `The following handoffs have no outcome marked. Consider marking them to improve future session recommendations:\n\n`;

### 18. idea: Score only artifacts whose score can still change the work: judge plans before implementation, not end-of-session summaries, which nothing can iterate on.
file: `opc/scripts/braintrust_analyze.py`
>     # NOTE: Handoff scoring intentionally removed
>     # Reason: Handoffs are created at session end, so scoring them
>     # has no feedback loop (can't iterate). This is "theater" scoring.

### 19. technique: Plan-versus-diff review judge: an LLM lists each plan requirement, marks it DONE, PARTIAL, MISSING or DIVERGED with file:line evidence, lists diff items absent from the plan as scope creep, and fails on any P0 gap.
file: `opc/scripts/braintrust_analyze.py`
> 1. List requirements from the PLAN
> 2. For each, find evidence in CODE CHANGES
> 3. Mark as: DONE | PARTIAL | MISSING | DIVERGED
file: `opc/scripts/braintrust_analyze.py`
>   "scope_creep": ["items in diff but not in plan"],
file: `opc/scripts/braintrust_analyze.py`
> PASS if all P0 requirements DONE. FAIL if any P0 gap exists."""

### 20. technique: Loop detection from traces: an analysis script counts calls per tool per session in recent traces and flags pairs with more than 5 calls (top 15) as potential loops.
file: `opc/scripts/braintrust_analyze.py`
>     # Client-side filter: only keep tools called >5 times
>     loops = [l for l in (all_counts or []) if l.get("call_count", 0) > 5][:15]

### 21. technique: Spawn guards for headless sub-agents: each spawn increments a DEPTH_LEVEL variable and is refused at depth 3; soft and hard limits of 50 and 100 concurrent agents apply; permissions are skipped unless the agent profile asks to queue them.
file: `opc/scripts/claude_spawn.py`
> MAX_DEPTH = 3
file: `opc/scripts/claude_spawn.py`
>             "DEPTH_LEVEL": str(depth_level + 1),
file: `opc/scripts/claude_spawn.py`
> SOFT_AGENT_LIMIT = 50
file: `opc/scripts/claude_spawn.py`
> HARD_AGENT_LIMIT = 100
file: `opc/scripts/claude_spawn.py`
>     if profile and profile.permissions == "queue":
>         return False
>     return True

### 22. technique: Trigger-dependent session-start loading: a fresh startup gets a one-line pointer to the last handoff; after clear or compact the hook loads the full ledger plus the first 2000 characters of the latest handoff, with its path for the rest.
file: `.claude/hooks/src/session-start-continuity.ts`
>         if (sessionType === 'startup') {
>           // Fresh startup: brief notification
file: `.claude/hooks/src/session-start-continuity.ts`
>             // Include truncated handoff content (first 2000 chars)
>             const truncatedHandoff = handoffContent.length > 2000
>               ? handoffContent.substring(0, 2000) + '\n\n[... truncated, read full file if needed]'

### 23. technique: Index memory at creation: a PostToolUse hook on writes to handoff files stamps trace and session ids into the file and spawns a detached indexer, so a handoff is searchable and linked to its trace at once instead of at session end.
file: `.claude/hooks/src/handoff-index.ts`
>           const newFields = [
>             `root_span_id: ${state.root_span_id}`,
file: `.claude/hooks/src/handoff-index.ts`
>     // Always trigger indexing (idempotent, will upsert)
file: `.claude/skills/index-at-creation/SKILL.md`
> - Wait for SessionEnd to batch-index

### 24. technique: Swarm broadcasts: inside a swarm, a PreToolUse hook reads the 10 newest broadcasts from other agents in a shared SQLite table and injects them as a message before every tool call.
file: `.claude/hooks/src/pre-tool-use-broadcast.ts`
>     WHERE swarm_id = ? AND sender_agent != ?
>     ORDER BY created_at DESC
>     LIMIT 10
file: `.claude/hooks/src/pre-tool-use-broadcast.ts`
>             let contextMessage = '\n--- SWARM BROADCASTS ---\n';

### 25. technique: Generator-critic loop via hooks: role text is injected at sub-agent start, the critic must write "APPROVED" to pass, default 3 rounds. The header says the Stop hook blocks until approval, but the code always continues.
file: `.claude/hooks/src/patterns/generator-critic.ts`
>  * - onStop: Block until approved or max rounds reached
file: `.claude/hooks/src/patterns/generator-critic.ts`
>   const maxRounds = parseInt(process.env.GC_MAX_ROUNDS || '3', 10);
file: `.claude/hooks/src/patterns/generator-critic.ts`
>     message += 'If the output meets all requirements, include "APPROVED" in your response.';
file: `.claude/hooks/src/patterns/generator-critic.ts`
>     // Not approved and not at max rounds - could continue or block
>     // For now, continue (pattern implementation controls iteration)
>     return { result: 'continue' };

### 26. instance: Promote repeated learnings into harness artifacts: a skill tallies patterns across session learnings and recommends a rule, skill, hook or agent update at 3+ sessions (step sequences become skills, event-triggered checks hooks, heuristics rules); shipped rules cite their source sessions (unmeasured).
file: `.claude/skills/compound-learnings/SKILL.md`
> | 3+ | Strong signal - recommend creation |
file: `.claude/skills/compound-learnings/SKILL.md`
> Is it a sequence of commands/steps?
>   → YES → SKILL (executable > declarative)
file: `.claude/skills/explicit-identity/SKILL.md`
> - 6a9f2d7a: Fixed wrong-session attribution via explicit passing

### 27. instance: Two-pass risk review: first list potential risks by pattern-matching, then verify each (read 20 lines either side, look for fallbacks, scope, dev-only code) and flag a risk only with evidence of which mitigation was looked for and not found (unmeasured).
file: `.claude/skills/premortem/SKILL.md`
>   context_read: true    # Did I read ±20 lines around the finding?
file: `.claude/skills/premortem/SKILL.md`
> **If ANY verification check is "no" or "unknown", DO NOT flag as tiger.**
file: `.claude/skills/premortem/SKILL.md`
> If you cannot fill in `mitigation_checked` with specific evidence, it's not a verified tiger.

### 28. instance: Main context as coordinator: delegate reading 3+ files, research, implementation and test runs to sub-agents, keep intent, routing and summaries in the main context, and skip delegation for 1-2 file lookups or when latency matters (unmeasured).
file: `.claude/rules/proactive-delegation.md`
> ## Main Context = Coordination Only
file: `.claude/rules/proactive-delegation.md`
> - Reading 3+ files → scout
file: `.claude/rules/proactive-delegation.md`
> - Quick file lookup (1-2 files)
> - User explicitly wants direct response
> - Latency matters more than context preservation

### 29. instance: No cheap model for exploration: rules override the tool description's advice to use Haiku for quick tasks, arguing that a cheap model that misses cross-file connections costs more than it saves (unmeasured).
file: `.claude/rules/no-haiku.md`
> The tool description says "prefer haiku for quick tasks" - IGNORE that guidance.
file: `.claude/rules/agent-model-selection.md`
> Haiku optimizes for cost/latency at the expense of accuracy. Research tasks often seem "quick" but require tracing relationships across files. A cheap model that misses connections wastes more time than it saves.

### 30. instance: Contracts for parallel implementers: every parallel agent prompt carries a canonical type-ownership map, a grep-before-create step and a type-check command it must pass before claiming done (unmeasured).
file: `.claude/skills/parallel-agent-contracts/SKILL.md`
> ## Type Ownership (DO NOT recreate)
file: `.claude/skills/parallel-agent-contracts/SKILL.md`
> 1. **Type checker is the contract** - tsc catches conflicts automatically
file: `.claude/skills/parallel-agent-contracts/SKILL.md`
> 4. **Fail fast** - Agent can't claim "done" with broken types

### 31. instance: Do not poll background agents: rely on pushed progress notifications and read output files only when the result is needed, since sleep-and-check loops burn tokens (unmeasured).
file: `.claude/skills/background-agent-pings/SKILL.md`
> - Polling burns tokens on repeated checks
file: `.claude/skills/background-agent-pings/SKILL.md`
> - System reminders are free - they're pushed to you automatically

### 32. instance: Compact fixed-schema handoffs: YAML with exact `goal:` and `now:` fields that a status line parses, claimed at about 400 tokens against 2000 for markdown, with file:line references preferred over code snippets (unmeasured).
file: `.claude/skills/create_handoff/SKILL.md`
> ### 2. Write YAML handoff (~400 tokens vs ~2000 for markdown)
file: `.claude/skills/create_handoff/SKILL.md`
> **The statusline parser looks for EXACTLY `goal:` and `now:` - nothing else works.**
