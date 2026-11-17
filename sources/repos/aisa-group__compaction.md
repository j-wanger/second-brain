---
repo: aisa-group__compaction
url: https://github.com/aisa-group/compaction
commit: 7a282c7b4845514a2cbf2f8fde384d58f055b6da
studied: 2026-11-16
files_read: [README.md, docs/COMPACTION.md, docs/diff-vs-upstream.patch, tools/compact/server.py, tools/compact/run_agent_loop.sh, agents/opencode_common/run_iterative.sh, packages/opencode/src/session/compaction.ts, packages/opencode/src/session/prompt.ts, packages/opencode/src/session/message-v2.ts, packages/opencode/src/agent/prompt/compaction.txt, packages/opencode/src/session/overflow.ts, packages/opencode/src/session/processor.ts, packages/opencode/src/session/retry.ts, packages/opencode/src/session/summary.ts, packages/opencode/src/session/instruction.ts, packages/opencode/src/session/prompt/max-steps.txt, packages/opencode/src/session/prompt/plan-reminder-anthropic.txt, packages/opencode/src/session/prompt/build-switch.txt, packages/opencode/src/tool/truncate.ts, packages/opencode/src/tool/truncation-dir.ts, packages/opencode/src/tool/batch.txt, packages/opencode/src/tool/task.txt, packages/opencode/src/agent/prompt/summary.txt, packages/opencode/src/agent/prompt/explore.txt, agents/opencode/solve.sh, agents/opencode_non_api/solve.sh, agents/opencode/human_readable_trace.py, docs/OPENCODE.md, AGENTS.md, specs/project.md]
deepened: 2026-11-16
---
Research fork of the OpenCode coding agent with extra context-compaction controls (tool-output pruning, reasoning clearing, saved history, model-invoked compaction), used for a paper studying how compaction affects agent benchmark performance. The repo holds the code only; no measured results are in it.

## Items

### 1. technique: On context overflow, try cheap trims first (prune old tool output, then clear old reasoning), re-estimate live tokens after each, and run a full LLM summary only if still overflowing.
file: `packages/opencode/src/session/prompt.ts`
> // Try prune, then clearThinking, only falling back to a full compaction if a
> // live recheck after a successful cheap step still shows overflow. If neither
> // step changes anything (disabled, or nothing left to trim), `stillOverflowing`
> // never leaves its default of `true`, so create() runs unconditionally -
> // byte-identical to the pre-live-recheck fallback behavior in that case.

### 2. technique: The post-trim recheck uses a chars/4 token estimate that cannot see system-prompt or tool-schema overhead, so it only counts as resolved below 0.85 of usable context.
file: `packages/opencode/src/session/compaction.ts`
> // isOverflowLive compares a heuristic (chars/4) token estimate against the same
> // usable-context threshold as the authoritative provider-reported check. The
> // estimate has no visibility into system-prompt/tool-schema overhead and can
> // undercount, so we only trust it to report "resolved" with headroom to spare.
> const LIVE_RECHECK_SAFETY_MARGIN = 0.85

### 3. technique: Tool-output pruning walks backward, skips the last 2 user turns, protects the newest 40_000 tokens of tool output and the skill tool, and acts only if over 20_000 tokens would be freed; pruned outputs become a placeholder.
file: `packages/opencode/src/session/compaction.ts`
> export const PRUNE_MINIMUM = 20_000
> export const PRUNE_PROTECT = 40_000
> const PRUNE_PROTECTED_TOOLS = ["skill"]
file: `packages/opencode/src/session/compaction.ts`
>           if (msg.info.role === "user") turns++
>           if (turns < 2) continue
file: `packages/opencode/src/session/message-v2.ts`
> const outputText = part.state.time.compacted ? "[Old tool result content cleared]" : part.state.output

### 4. technique: Reasoning clearing keeps thinking blocks only for the most recent keepThinkingTurns assistant turns (default 1) and marks older ones compacted so they leave future prompts.
file: `packages/opencode/src/session/compaction.ts`
> // goes backwards through assistant turns and preserves reasoning for only the
> // most recent keepThinkingTurns turns. Older reasoning parts are omitted from
> // future prompts by marking them compacted.
file: `docs/COMPACTION.md`
> | `keepThinkingTurns` | int (default 1) | Recent assistant turns whose reasoning is kept when `clearThinking` is on |

### 5. technique: Before summarizing, dump the full pre-compaction history to a JSON file and append a hint to the summary telling the agent to Read that file for details the summary lost.
file: `packages/opencode/src/session/compaction.ts`
> const hintText = `The full pre-compaction conversation has been saved to \`${savedFileRel}\` (relative to the working directory). Use the Read tool on that file if you need specific details that are not captured in the summary above.`

### 6. technique: Optionally re-append the first user message (the original task) verbatim after the compaction summary so the task statement survives lossy summarization.
file: `packages/opencode/src/session/compaction.ts`
>             const promptHint = `Here is the original task you were working on:\n\n${originalText}`

### 7. technique: Agent-initiated compaction: an MCP `compact` tool takes the model's own summary, a wrapper kills the session and restarts it with the summary plus the original task.
file: `tools/compact/server.py`
>         "Compact the context window. Call this when your context is getting full. "
>         "Provide a comprehensive summary that captures everything needed to continue: "
>         "the original task and all constraints, what you have tried (including dead ends "
>         "and why they failed), the current state of all files and artifacts, key findings, "
>         "and the concrete next steps. After compaction, you will only have access to this "
>         "summary — be thorough and specific."
file: `tools/compact/run_agent_loop.sh`
>     '[COMPACT SUMMARY]\n' + summary + '\n[END COMPACT SUMMARY]\n\n'
>     'Original task:\n' + original + '\n\n'
>     'Continue from where you left off based on the summary above.'

### 8. technique: Benchmark runs re-invoke the agent with --continue whenever it stops with text and no tool calls (no submit tool), until timer or iteration cap, mirroring PaperBench's IterativeAgent.
file: `agents/opencode_common/run_iterative.sh`
> # Runs the initial `opencode run "$PROMPT"`, then re-invokes `opencode run
> # --continue` (IterativeAgent-style, mirrors PaperBench's IterativeAgent: no
> # submit tool, auto-kick when the model emits text without further tool
> # calls) until the timer expires, the iteration cap is hit, or a fatal error
> # is detected.

### 9. technique: Overflow fires when provider-reported tokens (input + output + cache read + cache write) reach usable context: the input limit minus a reserve that defaults to min(20_000, max output tokens).
file: `packages/opencode/src/session/overflow.ts`
> const COMPACTION_BUFFER = 20_000
file: `packages/opencode/src/session/overflow.ts`
>   const reserved = input.cfg.compaction?.reserved ?? Math.min(COMPACTION_BUFFER, maxOutput)
>   const fallbackReserved = Math.max(reserved, maxOutput)
>   return input.model.limit.input ? input.model.limit.input - reserved : context - fallbackReserved
file: `packages/opencode/src/session/overflow.ts`
>     input.tokens.total || input.tokens.input + input.tokens.output + input.tokens.cache.read + input.tokens.cache.write

### 10. technique: Tool output over 2000 lines or 50 KB is saved whole to a file and replaced by a preview plus a hint; when the agent may spawn subagents, the hint tells it to delegate reading the file instead of reading it itself.
file: `packages/opencode/src/tool/truncate.ts`
>   export const MAX_LINES = 2000
>   export const MAX_BYTES = 50 * 1024
file: `packages/opencode/src/tool/truncate.ts`
>           ? `The tool call succeeded but the output was truncated. Full output saved to: ${file}\nUse the Task tool to have explore agent process this file with Grep and Read (with offset/limit). Do NOT read the full file yourself - delegate to save context.`
>           : `The tool call succeeded but the output was truncated. Full output saved to: ${file}\nUse Grep to search the full content or Read with offset/limit to view specific sections.`
file: `packages/opencode/src/tool/truncate.ts`
>   const RETENTION = Duration.days(7)

### 11. technique: Doom-loop guard: when the last 3 tool parts are the same tool with identical JSON input, the harness raises a `doom_loop` permission request instead of silently continuing.
file: `packages/opencode/src/session/processor.ts`
>   const DOOM_LOOP_THRESHOLD = 3
file: `packages/opencode/src/session/processor.ts`
>                     part.tool === value.toolName &&
>                     part.state.status !== "pending" &&
>                     JSON.stringify(part.state.input) === JSON.stringify(value.input),
file: `packages/opencode/src/session/processor.ts`
>                 permission: "doom_loop",

### 12. technique: On an agent's last allowed step, the harness appends an assistant-role message that disables tools and demands a text summary of work done, remaining tasks and next steps.
file: `packages/opencode/src/session/prompt.ts`
>             const maxSteps = agent.steps ?? Infinity
>             const isLastStep = step >= maxSteps
file: `packages/opencode/src/session/prompt.ts`
>                   messages: [...modelMsgs, ...(isLastStep ? [{ role: "assistant" as const, content: MAX_STEPS }] : [])],
file: `packages/opencode/src/session/prompt/max-steps.txt`
> The maximum number of steps allowed for this task has been reached. Tools are disabled until next user input. Respond with text only.

### 13. technique: LLM call retry never retries context-overflow errors, honours retry-after-ms / retry-after headers, and otherwise backs off exponentially from 2 s by factor 2, capped at 30 s without headers.
file: `packages/opencode/src/session/retry.ts`
>   export const RETRY_INITIAL_DELAY = 2000
>   export const RETRY_BACKOFF_FACTOR = 2
>   export const RETRY_MAX_DELAY_NO_HEADERS = 30_000 // 30 seconds
file: `packages/opencode/src/session/retry.ts`
>     // context overflow errors should not be retried
>     if (MessageV2.ContextOverflowError.isInstance(error)) return undefined

### 14. technique: Instruction files load in two tiers: the first project-level AGENTS.md/CLAUDE.md found walking up (not every ancestor's), then, when the agent reads a file, nearer instruction files above that file are attached once per message.
file: `packages/opencode/src/session/instruction.ts`
>           // The first project-level match wins so we don't stack AGENTS.md/CLAUDE.md from every ancestor.
file: `packages/opencode/src/session/instruction.ts`
>           // Walk upward from the file being read and attach nearby instruction files once per message.

### 15. technique: Mode switches are injected as synthetic text parts on the latest user message: a plan-mode reminder forbidding edits while in plan, and a build-switch notice on the first build turn after plan.
file: `packages/opencode/src/session/prompt.ts`
>           const wasPlan = input.messages.some((msg) => msg.info.role === "assistant" && msg.info.agent === "plan")
>           if (wasPlan && input.agent.name === "build") {
file: `packages/opencode/src/session/prompt/plan-reminder-anthropic.txt`
> Plan mode is active. The user indicated that they do not want you to execute yet -- you MUST NOT make any edits (with the exception of the plan file mentioned below), run any non-readonly tools (including changing configs or making commits), or otherwise make any changes to the system. This supersedes any other instructions you have received.
file: `packages/opencode/src/session/prompt/build-switch.txt`
> Your operational mode has changed from plan to build.

### 16. technique: Trace analysis flags a compaction event wherever a step's input tokens fall below (1 - 0.20) of the previous step, so compactions are visible in agent logs without harness events.
file: `agents/opencode/human_readable_trace.py`
> COMPACTION_DROP_THRESHOLD = 0.20
file: `agents/opencode/human_readable_trace.py`
>     if (prev_input_tokens > 0 and input_tokens > 0
>             and input_tokens < prev_input_tokens * (1 - COMPACTION_DROP_THRESHOLD)):

### 17. instance: The compaction summarizer can run on a different model than the main agent, set per run through an environment variable. (unmeasured)
file: `agents/opencode/solve.sh`
> # Use a different model for compaction summarization if specified.
> if compact_model:
>     config.setdefault('agent', {})
>     config['agent']['compaction'] = {'model': compact_model}

### 18. finding: A benchmark-harness misconfiguration looked like a model failure: 10/10 runs of one Claude config failed identically with "Model not found" because the API key was never set in the container.
file: `agents/opencode/solve.sh`
> # an "opencode" (billed-API) run with an anthropic/* agent_config silently
> # gets no anthropic provider block at all and fails every time with
> # "Model not found: anthropic/<model>" (looks like a models.json/auth-plugin
> # issue but isn't -- confirmed 2026-09-23 on the jarun/fd compat-shim
> # regrade: 10/10 opencode_anthropic_claude-opus-4-6 runs failed identically,
> # ANTHROPIC_API_KEY was simply never set in the container).
limits: one task regrade (jarun/fd compat-shim), one model config; an operational note in a script comment, not a reported result.

### 19. instance: Reasoning capture is harness-dependent: without a reasoning-effort variant Claude thinking does not engage, and without a persist flag OpenAI/Gemini reasoning tokens are spent but discarded. (unmeasured)
file: `agents/opencode_non_api/solve.sh`
> # --variant selects a reasoning-effort variant (e.g. high, max) -- required for
> # Claude's extended/adaptive thinking to engage at all (off by default without
> # it). --thinking makes opencode persist the returned reasoning as a session
> # part -- without it, reasoning tokens can still be spent (OpenAI/Gemini) but
> # the content is discarded and never captured.
