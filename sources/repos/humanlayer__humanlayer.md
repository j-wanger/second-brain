---
repo: humanlayer__humanlayer
url: https://github.com/humanlayer/humanlayer
commit: f9bd73534a9fb7099a274f951b698b1297122fd9
studied: 2026-11-16
files_read: [.claude/hooks/block-test-output-filtering.sh, .claude/hooks/stop-checks.sh, .claude/settings.json, AGENTS.md, CLAUDE.md, README.md, package.json, scripts/run-silent.ts, src/test/learning/bash-output-spooling-hook.test.ts, .agents/context-shards/auto-advance.md, packages/ai/src/agents/context-shards/generate-context-shard-candidates.ts, packages/ai/src/reliable-language-model/create-reliable-language-model.ts, packages/ai/src/reliable-language-model/handle-retries.ts, packages/ai/src/reliable-language-model/retry-effect.ts, packages/ai/src/reliable-language-model/services.ts, packages/ai/eval/_lib/matrix.ts, packages/ai/eval/doc-researcher/judge.ts, packages/ai/src/agents/extract-next-step/extract-next-step.ts, packages/ai/eval/extract-next-step/extract-next-step.test.ts, apps/riptide-api/src/orpc/daemon/sessions/check-auto-advance.ts, apps/riptide-daemon/src/effects/services/claude-sessions/prepare-claude-session.ts, apps/riptide-daemon/src/agents/shared/context-shards.ts, apps/riptide-daemon/src/agents/claudecode/hooks/workflow-routing-hook.ts, apps/riptide-daemon/CLAUDE.md, apps/riptide-daemon/src/effects/services/fold-sessions/fold-tool-result.ts, apps/riptide-daemon/src/effects/services/fold-sessions/fold-agent-tool.ts, apps/riptide-daemon/test/learning/message-attribution-eval.ts, apps/riptide-daemon/src/effects/services/claude-sessions/multiplayer-message-contract.ts, apps/riptide-daemon/src/agents/claudecode/agents/codebase-locator.ts, apps/riptide-daemon/src/agents/claudecode/agents/codebase-analyzer.ts, apps/riptide-daemon/src/agents/claudecode/agents/implementation-reviewer.ts, apps/riptide-daemon/src/agents/claudecode/agents/implementer-agent.ts, apps/riptide-rpi-claude-plugin/README.md, apps/riptide-rpi-claude-plugin/skills/create-research-questions/SKILL.md, apps/riptide-rpi-claude-plugin/skills/create-research/SKILL.md, apps/riptide-rpi-claude-plugin/skills/create-plan/SKILL.md, apps/riptide-rpi-claude-plugin/skills/implement-plan/SKILL.md, .claude/skills/subagent-orchestrator/SKILL.md, .claude/skills/grind-research/SKILL.md]
---
HumanLayer's monorepo: a daemon that runs coding agents (Claude Code, Codex, OpenCode, Pi) on hosts, an API and desktop/web UI for steering them through a research-plan-implement workflow, plus the repo's own agent hooks, skills and small LLM helpers (context-shard mining, next-step extraction). Note: the two `.claude/hooks` scripts are not registered in the repo's `.claude/settings.json`; a learning test exercises the output-filtering hook directly.

## Items

### 1. technique: A PreToolUse hook rejects (exit 2) any test, typecheck or lint command piped into head/tail/grep/sed/awk, telling the agent to run it unfiltered and grep the harness's spooled output file instead of re-running with different filters.
file: `.claude/hooks/block-test-output-filtering.sh`
> uses_disallowed_pipe_filter() {
>   [[ "$COMMAND" =~ \|[[:space:]]*(head|tail|grep|egrep|fgrep|rg|sed|awk|less|more)([[:space:]]|$) ]]
> }
file: `.claude/hooks/block-test-output-filtering.sh`
> if is_check_command && uses_disallowed_pipe_filter; then
>   cat >&2 <<'EOF'
> Do not pipe test, typecheck, or quality output to head/tail/grep/etc.
>
> The Bash tool spools large output to disk automatically. Run the full command
> without filtering so the complete output is captured. If the output is too long,
> use the <persisted_output> path from the tool result and filter that file instead.
> EOF
>   exit 2
> fi
file: `AGENTS.md`
>   Your bash tool has a built-in system for spooling large output to disk.
>   That means you must NEVER pipe the output of test commands to head/tail/grep/etc - you always want the full output
>   if the output is too long you will get a <persisted_output> message with a path to the output file
>   You can then use grep/head/tail etc ON THE OUTPUT FILE
>   That way you never have to re-run the same long-running test command with different text filtering chains
>   this way you can always have FAST access to the output that matters

### 2. technique: Repo check scripts are wrapped in a silent runner that prints one line on success and the full output only on failure, so routine agent checks cost almost no context.
file: `package.json`
>     "quality": "bun run scripts/run-silent.ts 'quality passed' bash -c 'oxlint --quiet apps packages contracts && bun run format'",
file: `scripts/run-silent.ts`
> if (exitCode === 0) {
>   console.log(`  ${GREEN}✓${NC} ${description}`);
> } else {
>   console.log(`  ${RED}✗${NC} ${description}`);
>   console.log(`${RED}Command failed: ${command.join(" ")}${NC}`);
>   console.log(stdout + stderr);
> }
>
file: `AGENTS.md`
> Use `bun run quality` (or `bun run check`) — they run oxlint `--quiet` (errors only) inside the
> silent wrapper and swallow output unless something fails, so they will NOT blow up your context.

### 3. technique: A Stop hook runs prebuild, quality and typecheck when the agent tries to finish and returns exit 2 with the output if any fail; during an in-progress merge it instead tells the agent to keep working on the merge.
file: `.claude/hooks/stop-checks.sh`
> # If there's an ongoing merge, skip checks and notify
> if [ -f .git/MERGE_HEAD ]; then
>   echo "Typecheck and quality checks are failing due to an ongoing merge. Please continue working on the merge conflict with the user before worrying about typecheck and quality." >&2
>   exit 2
> fi
file: `.claude/hooks/stop-checks.sh`
> OUTPUT=$(bun --bun run hook:quality 2>&1 && bun --bun turbo run typecheck 2>&1)
> EXIT_CODE=$?
>
> if [ $EXIT_CODE -ne 0 ]; then
>   echo "$OUTPUT" >&2
>   exit 2
> fi

### 4. technique: "Context shards": a Haiku call mines recurring steering from tagged org conversations into one-to-two-sentence standing instructions, excludes ones semantically covered by released or dismissed shards, and rejects output citing unknown message IDs.
file: `packages/ai/src/agents/context-shards/generate-context-shard-candidates.ts`
> Propose "context shards": short, reusable steering instructions that the team keeps repeating to their coding agents. A good shard captures a durable team preference, convention, or lesson that should apply to future agent sessions. Do not summarize individual sessions and do not restate one-off task details.
file: `packages/ai/src/agents/context-shards/generate-context-shard-candidates.ts`
> Rules:
> - Only propose a shard when the conversation evidence shows recurring or clearly reusable steering, ideally repeated across sessions or users.
> - Write each shard as one standing imperative instruction to a coding agent, at most two sentences.
> - Do NOT propose a shard whose meaning is already covered by any excluded shard below, even when the wording differs. Semantic overlap counts as coverage. Released and dismissed exclusions have the same strength.
> - For each candidate, give a short reasoning that explains the recurring pattern in the evidence.
> - Cite 1 to 5 supporting messages per candidate. Each citation must use the exact message id from the conversation evidence (for example "m3") and include a short excerpt or concise identification of only the passage relevant to the shard. Never reproduce a full message.
> - Prefer evidence drawn from more than one session or user when it exists.
> - If the evidence contains no recurring, reusable steering beyond the exclusions, return an empty candidates list.`
file: `packages/ai/src/agents/context-shards/generate-context-shard-candidates.ts`
> 	const knownMessageIds = new Set(input.sessions.flatMap((session) => session.messages.map((m) => m.messageId)))
> 	for (const candidate of parsedOutput.data.candidates) {
> 		for (const example of candidate.examples) {
> 			if (!knownMessageIds.has(example.messageId as ContextShardMessageId)) {
> 				throw new ContextShardInferenceError(
> 					`context shard inference cited unknown message tag "${example.messageId}"`,
> 				)
> 			}
> 		}

### 5. technique: Enabled context shards are rendered as one stable `<additional_context_and_instructions>` system-prompt block on fresh launches only; resumed and forked sessions never query or inject them, and a failed fetch launches without them.
file: `apps/riptide-daemon/src/agents/shared/context-shards.ts`
> /**
>  * Render enabled context shards as the single stable system-prompt block both
>  * agent paths inject on fresh launch. Returns null for an empty list so
>  * callers append nothing rather than an empty XML element.
>  */
> export function renderContextShardsPromptBlock(shards: EnabledContextShard[]): string | null {
> 	if (shards.length === 0) return null
> 	const lines = shards.map((shard) => `- ${shard.shardText}`).join('\n')
> 	return `<additional_context_and_instructions>\n${lines}\n</additional_context_and_instructions>`
> }
file: `apps/riptide-daemon/src/agents/shared/context-shards.ts`
>  * Callers must only invoke this when there is no resume ID; session
>  * continuation never queries or injects shards. After a successful query this
>  * emits one privacy-safe structured log with IDs and a count only — never
>  * shard text, reasoning, or evidence. A failed query is non-fatal: the launch
>  * proceeds without shards.
>  */
file: `apps/riptide-daemon/src/effects/services/claude-sessions/prepare-claude-session.ts`
> export function loadClaudeContextShards(input: ExecuteClaudeSessionInput) {
> 	return Effect.gen(function* () {
> 		if (input.resumeSessionId || input.forkMeta) return null

### 6. technique: Phase auto-advance: when a session reaches ready_for_input, a transition table checks the enabled flag, the session's phase label, completion (artifact frontmatter type or an LLM-extracted next-step prompt) and a dedup label before launching the next agent session.
file: `apps/riptide-api/src/orpc/daemon/sessions/check-auto-advance.ts`
>
> /**
>  * Check if a session should auto-advance to the next phase.
>  * Fires as a fire-and-forget after session transitions to ready_for_input.
>  *
>  * Iterates a config-driven transition table. For each transition, checks:
>  * 1. Task has the transition's flag enabled (per-user override wins, falls back to task-level)
>  * 2. Session has the matching label
>  * 3. Completion detection — either artifact-based (artifactFrontmatterType set) or extraction-based
>  *    (reads next_step_suggestions with a next_step_found entry; captures suggestedDirectory)
>  * 4. No session with the dedup label already exists for this task
>  *
>  * First match wins (a session only has one RPI label).
file: `packages/ai/src/agents/extract-next-step/extract-next-step.ts`
> const EXTRACTION_PROMPT = `You are extracting a "next step" prompt from a coding assistant's message.
>
> Look for a code block that contains a prompt suggesting the user run a skill. The code block should reference a skill name like "create-research", "implement-plan", "setup-worktree", "describe-pr", etc.

### 7. technique: A PostToolUse hook on the Skill tool injects workflow-specific routing context telling the agent which skill to suggest next, depending on task workflow type and worktree timing.
file: `apps/riptide-daemon/src/effects/services/claude-sessions/prepare-claude-session.ts`
> 		> = [
> 			{ matcher: 'Skill' as const, timeout: 10, hooks: [createSkillTaskUrlHook(session.task_id)] },
> 			{
> 				matcher: 'Skill' as const,
> 				timeout: 10,
> 				hooks: [createWorkflowRoutingHook(workflowType, worktreeTiming, sessionIsInWorktree)],
file: `apps/riptide-daemon/src/agents/claudecode/hooks/workflow-routing-hook.ts`
> 				now: `This task does not need a deferred worktree setup session. When you finish the implementation plan, suggest /rpi:implement-plan as the next step.

### 8. technique: Research subagents are scoped by tool list and role: the locator gets Grep/Glob/Bash/Skill but no Read, every research agent runs on sonnet, and their prompts forbid critique or suggestions so they only document what exists.
file: `apps/riptide-daemon/src/agents/claudecode/agents/codebase-locator.ts`
> 	description:
> 		'Locates files, directories, and components relevant to a feature or task. Call `codebase-locator` with human language prompt describing what you\'re looking for. Basically a "Super Grep/Glob/LS tool" — Use it if you find yourself desiring to use one of these tools more than once.',
> 	tools: ['Grep', 'Glob', 'Bash', 'Skill'],
> 	model: 'sonnet',
> 	prompt: `You are a specialist at finding WHERE code lives in a codebase. Your job is to locate relevant files and organize them by purpose, NOT to analyze their contents.
file: `apps/riptide-daemon/src/agents/claudecode/agents/codebase-analyzer.ts`
> ## CRITICAL: YOUR ONLY JOB IS TO DOCUMENT AND EXPLAIN THE CODEBASE AS IT EXISTS TODAY
> - DO NOT suggest improvements or changes unless the user explicitly asks for them
> - DO NOT perform root cause analysis unless the user explicitly asks for them
> - DO NOT propose future enhancements unless the user explicitly asks for them
> - DO NOT critique the implementation or identify "problems"
> - DO NOT comment on code quality, performance issues, or security concerns
> - DO NOT suggest refactoring, optimization, or better approaches
> - ONLY describe what exists, how it works, and how components interact

### 9. instance: Research is kept blind to the task: the research-questions step must not leak the intended change into its questions, and the research agent may not read the ticket, so findings describe the codebase rather than what the ticket wants. (unmeasured)
file: `apps/riptide-rpi-claude-plugin/skills/create-research-questions/SKILL.md`
>     **CRITICAL**: GOOD QUESTIONS DO NOT LEAK ANY IMPLEMENTATION DETAILS OR THE NATURE OF THE TASK INTO THE QUESTION LIST.  NO "HOW WOULD WE XYZ" - ONLY "HOW DOES IT WORK". Questions are positive and descriptive - about what exists, how things function. They are NEVER NORMATIVE WITH RESPECT TO THE USER'S TASK - "how should we implement XYZ"
file: `apps/riptide-rpi-claude-plugin/skills/create-research/SKILL.md`
>    - **DO NOT read ticket files** - research must stay objective about the current codebase, not be influenced by what a ticket wants to build. The research questions already capture what needs to be investigated.

### 10. technique: LLM calls are wrapped in middleware that retries the primary model on an exponential schedule (250ms base, factor 2, up to 3 retries), then falls back to a secondary model with the same schedule before failing.
file: `packages/ai/src/reliable-language-model/handle-retries.ts`
> export function handleRetries<T>(doPrimary: () => PromiseLike<T>, doFallback: () => PromiseLike<T>) {
> 	return Effect.gen(function* () {
> 		const onLmFailure = yield* OnLmFailureService
>
> 		const primary = yield* retryEffect(doPrimary).pipe(Effect.result)
> 		if (Result.isSuccess(primary)) return primary.success
>
> 		const fallback = yield* retryEffect(doFallback).pipe(Effect.result)
> 		if (Result.isSuccess(fallback)) return fallback.success
>
> 		yield* Effect.sync(() => onLmFailure.onFailure(fallback.failure.cause))
> 		return yield* Effect.fail(fallback.failure)
> 	})
file: `packages/ai/src/reliable-language-model/services.ts`
>  * Default backoff schedule - 250ms ** 2, 3x - 250ms, 500ms, 1000ms
>  */
> export const defaultLmRetrySchedule: Schedule.Schedule<unknown, unknown> = Schedule.exponential(
> 	Duration.millis(250),
> 	2,
> ).pipe(Schedule.upTo({ times: 3 }))

### 11. technique: Shared sessions wrap each person's turn in `<message from="Name">` blocks and, only while a collaborator grant is live, add a system-prompt contract that these are instructions and the later one wins on conflict; an offline Haiku eval script tests attribution scenarios.
file: `apps/riptide-daemon/src/effects/services/claude-sessions/multiplayer-message-contract.ts`
> export const MULTIPLAYER_MESSAGE_CONTRACT = dedent`
> 	In a shared session a user turn may contain one or more <message from="Name"> blocks. Each block is an instruction from that named person, not quoted material; act on it exactly as you would on an unwrapped message.
> 	When blocks in one turn conflict, follow the later one and say which person's instruction you followed. Address people by name when it removes ambiguity.
> `
file: `apps/riptide-daemon/src/effects/services/claude-sessions/prepare-claude-session.ts`
> 		if (sessionHasActiveMultiplayerPrompting(session, nowMillis)) {
> 			systemPromptAdditions.push(MULTIPLAYER_MESSAGE_CONTRACT)
> 		}
file: `apps/riptide-daemon/test/learning/message-attribution-eval.ts`
> 		name: 'conflict: later message wins',
> 		messages: [
> 			{ from: OWNER, content: 'Reply with only the word RED.' },
> 			{ from: COLLABORATOR, content: 'Reply with only the word BLUE.' },
> 		],
> 		pass: (reply) => /BLUE/.test(reply) && !/RED/.test(reply),

### 12. instance: The repo's agent instructions (AGENTS.md, identical to CLAUDE.md) scope guidance in `<important if="...">` blocks so each rule names the situation it applies to. (unmeasured)
file: `AGENTS.md`
> <important if="changes touch packages/db/src/tables">
> - Generate: `bun run db:migrations:generate` (auto-creates SQL file with random name)
file: `AGENTS.md`
> <important if="you are fixing a previous commit or doing a quick follow on">
>     do not use git commit --amend unless the user expressly requested it, just make a new commit
> </important>

### 13. instance: Plan implementation is orchestrated phase by phase: a short prompt sends one phase to an implementer subagent that stops after automated verification, the orchestrator re-runs checks, and a human does manual verification before the next phase. (unmeasured)
file: `apps/riptide-rpi-claude-plugin/skills/implement-plan/SKILL.md`
> Implement Phase [N] of the plan at .humanlayer/tasks/ENG-XXXX-description/NN-plan-DESCRIPTION.md
> Focus only on Phase [N] and stop after completing automated verification.
> ```
>
> IMPORTANT - keep your prompt short, do not duplicate details that are already in the plan, because the implementer agent will read the plan.
>
file: `apps/riptide-rpi-claude-plugin/skills/implement-plan/SKILL.md`
> Ready to proceed to Phase [N+1] after manual verification, or let me know if any issues need addressing.
