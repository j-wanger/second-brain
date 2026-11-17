---
repo: parcadei__Continuous-Claude-v3
url: https://github.com/parcadei/Continuous-Claude-v3
commit: d07ff4b06b62f43771bc0c927d0211b734d6149e
studied: 2026-11-16
files_read: [README.md, docs/TLDR.md, docs/skill-activation.md, docs/tools/memory.md, .claude/hooks/src/skill-activation-prompt.ts, .claude/hooks/src/tldr-read-enforcer.ts, .claude/hooks/src/compiler-in-the-loop.ts, .claude/hooks/src/memory-awareness.ts, .claude/hooks/src/pre-compact-continuity.ts, .claude/hooks/src/transcript-parser.ts, .claude/hooks/src/file-claims.ts, .claude/rules/claim-verification.md, .claude/skills/agent-context-isolation/SKILL.md, .claude/skills/no-task-output/SKILL.md, .claude/agents/memory-extractor.md, opc/scripts/core/memory_daemon.py]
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
