---
repo: aisa-group__compaction
url: https://github.com/aisa-group/compaction
commit: 7a282c7b4845514a2cbf2f8fde384d58f055b6da
studied: 2026-11-16
files_read: [README.md, docs/COMPACTION.md, docs/diff-vs-upstream.patch, tools/compact/server.py, tools/compact/run_agent_loop.sh, agents/opencode_common/run_iterative.sh, packages/opencode/src/session/compaction.ts, packages/opencode/src/session/prompt.ts, packages/opencode/src/session/message-v2.ts, packages/opencode/src/agent/prompt/compaction.txt]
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
