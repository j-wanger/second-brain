---
repo: carlrannaberg__claudekit
url: https://github.com/carlrannaberg/claudekit
commit: f22a4f9030520394bf1a517b46ad7585badf5130
studied: 2026-11-16
files_read: [README.md, docs/guides/self-review.md, docs/internals/prompting-guide.md, reports/SUBAGENT_EVAL_FRAMEWORK_REVISED_COMPLETENESS.md, reports/testing/AGENT-MANUAL-TESTING-2025-08-09.md, cli/hooks/self-review.ts, cli/hooks/check-todos.ts, cli/hooks/check-comment-replacement.ts, cli/hooks/codebase-map.ts, cli/hooks/constants.ts, cli/hooks/profile.ts, cli/hooks/thinking-level.ts, cli/hooks/subagent-detector.ts, cli/hooks/base.ts, cli/hooks/sensitive-patterns.ts, cli/hooks/file-guard/index.ts, cli/hooks/file-guard/file-protection-service.ts, src/commands/research.md, src/agents/research-expert.md, src/agents/code-search.md, src/agents/triage-expert.md]
---
A toolkit of Claude Code hooks, slash commands and sub-agent definitions: guard hooks that check or block the agent's edits, file access and stopping, plus context-injection hooks, git checkpoints and multi-agent research and review commands.

## Items

### 1. technique: Self-review stop gate: when the agent tries to stop, a Stop/SubagentStop hook blocks it with one random question per focus area, but only if code files changed since the last review marker in the transcript; it never fires inside a stop-hook loop.
file: `cli/hooks/self-review.ts`
> // Don't trigger if already in a stop hook loop
> if (stopHookActive === true) {
file: `cli/hooks/self-review.ts`
> // Check for changes since the last review marker
> const hasChanges = parser.hasFileChangesSinceMarker(SELF_REVIEW_MARKER, targetPatterns);
file: `cli/hooks/self-review.ts`
> this.jsonOutput({
> decision: 'block',
> reason: reviewMessage,
> });
file: `docs/guides/self-review.md`
> 3. **Randomized Questions** - Uses different prompts each time to maintain effectiveness

### 2. technique: Todo-completion stop gate: a Stop/SubagentStop hook reads the latest todo state from the transcript and blocks stopping while any item is not completed, listing the open items back to the agent.
file: `cli/hooks/check-todos.ts`
> const incompleteTodos = todoState.filter((todo) => todo.status !== 'completed');
file: `cli/hooks/check-todos.ts`
> } incomplete todo items. You must complete all tasks before stopping:\n\n${incompleteTodos

### 3. technique: Anti-shortcut edit check: after an Edit/MultiEdit, a hook flags code replaced by comment-only text of similar size (non-doc files) and returns exit code 2 with instructions to delete code cleanly.
file: `cli/hooks/check-comment-replacement.ts`
> // Violation: code (non-comments with content) replaced with only comments
> // AND it looks like a replacement (not a deletion of a section)
> if (newIsAllComments && isLikelyReplacement) {
file: `cli/hooks/check-comment-replacement.ts`
> const isLikelyReplacement = sizeDifference <= Math.max(2, oldNonEmptyLines.length * 0.5);
file: `cli/hooks/check-comment-replacement.ts`
> return { exitCode: 2 };

### 4. technique: Once-per-session codebase map: a SessionStart/UserPromptSubmit hook injects a project map as additional context, records a per-session flag so it is not repeated, and cuts it to 9000 characters under the 10000-character prompt-hook limit.
file: `cli/hooks/codebase-map.ts`
> let contextMessage = `📍 Codebase Map (loaded once per session):\n\n${result.output}`;
file: `cli/hooks/codebase-map.ts`
> const MAX_CONTEXT_LENGTH = 9000; // Leave 1,000 chars for other hooks
file: `cli/hooks/constants.ts`
> /** Maximum output characters before Claude Code truncates */
> MAX_OUTPUT_CHARS: 10000,

### 5. technique: Per-sub-agent hook opt-out: an agent definition lists `disableHooks`; on SubagentStop the hook base finds the running sub-agent type from the last 50 transcript entries and skips listed hooks (for example self-review and project-wide test runs for a search agent).
file: `src/agents/code-search.md`
> disableHooks: ['typecheck-project', 'lint-project', 'test-project', 'self-review']
file: `cli/hooks/subagent-detector.ts`
> // We look at the last 50 entries to find a Task tool use
> const recentLines = lines.slice(-50);
file: `cli/hooks/base.ts`
> if (payload.hook_event_name === 'SubagentStop') {
> const isDisabled = await isHookDisabledForSubagent(this.name, transcriptPath);

### 6. technique: Sensitive-file guard on agent tools: a PreToolUse hook on Read/Edit/MultiEdit/Write/Bash denies access to paths matching merged AI ignore files or default patterns, and uses regex heuristics for Bash pipelines such as find .env piped to xargs cat.
file: `cli/hooks/file-guard/index.ts`
> matcher: 'Read|Edit|MultiEdit|Write|Bash',
file: `cli/hooks/file-guard/index.ts`
> const findEnvToCat = /\bfind\b[\s\S]*?-name\s+(["'])?\.env\1?[\s\S]*?\|[\s\S]*?\bxargs\b[\s\S]*?\bcat\b/i;
file: `cli/hooks/file-guard/file-protection-service.ts`
> '.agentignore',    // OpenAI Codex CLI
> '.aiignore',       // JetBrains AI Assistant

### 7. instance: Filesystem handoff for research sub-agents: each writes its full report to a file and returns only the path plus a short summary, and the lead agent reads the files to synthesize; the command claims a 90% token reduction but reports no measurement. (unmeasured)
file: `src/commands/research.md`
> Each subagent saves full report to `/tmp/research_[timestamp]_[topic].md` and returns only:
> - File path to the full report
> - Brief 2-3 sentence summary
file: `src/commands/research.md`
> - 90% reduction in token usage (passing paths vs full reports)

### 8. technique: Reasoning-effort injection: a UserPromptSubmit hook appends a thinking keyword to every prompt as hidden context, configurable from level 0 (none) to 3 (`ultrathink`), default level 2 (`megathink`).
file: `cli/hooks/thinking-level.ts`
> 1: 'think',
> 2: 'megathink',
> 3: 'ultrathink',
file: `cli/hooks/thinking-level.ts`
> // Get the configured level (default to 2)
> const level = config.level ?? 2;
