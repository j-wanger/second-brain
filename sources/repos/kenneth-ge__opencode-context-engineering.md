---
repo: kenneth-ge__opencode-context-engineering
url: https://github.com/kenneth-ge/opencode-context-engineering
commit: 0471f6d874bf1360a783bdaa9b0a650bb93b670d
studied: 2026-11-16
files_read: [README.md, prompts.md, specs/project.md, packages/opencode/src/tool/context-truncate.ts, packages/opencode/src/tool/context-summarize.ts, packages/opencode/src/tool/context-list.ts, packages/opencode/src/tool/context-retrieve.ts, packages/opencode/src/session/prompt.ts, packages/opencode/src/session/message-v2.ts, packages/opencode/src/tool/lock.ts, packages/opencode/src/lock/daemon.ts, packages/opencode/src/tool/truncate.ts, packages/opencode/test/e2e/run-targeted-truncation-test.ts, packages/opencode/test/e2e/run-lock-test.ts, packages/opencode/test/e2e/targeted-truncation-results.json, packages/opencode/test/e2e/targeted-truncation-results.html, packages/opencode/test/e2e/lock-results.json, packages/opencode/test/e2e/lock-results.html, packages/opencode/test/e2e/combined-results.html]
---
A research fork of the OpenCode coding agent that gives the model tools to manage its own context window (truncate, summarize, list, retrieve tool outputs), nudges it with size-triggered reminders, and adds an OS-level file immutability lock the agent can apply to paths it is told not to touch.

## Items

### 1. idea: Let the model decide what leaves its context, at finer grain than compaction, and make every removal reversible so it can be used aggressively.
file: `README.md`
> Long-running agent sessions degrade as the context window fills with stale tool output
> — performance and reliability fall off well before the hard token limit. Compaction
> helps, but it is coarse (it clears or rewrites everything at once) and the model has no
> say in *what* it keeps. This fork hands that control to the model through four tools.

### 2. technique: Truncation and summarization only set a flag (and optional model-authored summary) on the stored tool part; the original stays in the DB, the substitution happens when messages are rendered for the model, and context_retrieve restores it.
file: `packages/opencode/src/session/message-v2.ts`
>               const outputText = part.state.time.compacted
>                 ? "[Old tool result content cleared]"
>                 : part.state.time.contextTruncated
>                   ? part.state.contextSummary
>                     ? `[Tool output cleared from context — model-authored summary below]\n${part.state.contextSummary}`
>                     : "<Truncated>"
>                   : part.state.output
file: `packages/opencode/src/tool/context-truncate.ts`
>       // Set the flag — original output is preserved in DB
>       part.state.time.contextTruncated = Date.now()
>       await Session.updatePart(part)

### 3. technique: Default bulk truncation hides the middle 80% of still-active tool outputs, keeping the first and last 10%; already-cleared outputs and the context-management tools themselves are excluded, so repeated calls keep clearing newly stale material.
file: `packages/opencode/src/tool/context-truncate.ts`
> export function selectMiddleIndices(allParts: IndexedToolPart[], percent: number): Set<number> {
>   const active = allParts.filter((p) => isActive(p.part))
>   if (active.length <= 2) return new Set()
>
>   const removePercent = Math.min(Math.max(percent, 0), 100) / 100
>   const keepPercent = (1 - removePercent) / 2
file: `packages/opencode/src/tool/context-truncate.ts`
> /** Tools whose outputs should never be truncated (metadata-only, not content). */
> const CONTEXT_MANAGEMENT_TOOLS = new Set([
file: `README.md`
> | **`context_truncate`** | Hides tool-call outputs to reclaim context space. By default it targets the **middle 80%** of *active* outputs (the part of the conversation least likely to still matter), keeping the first and last 10% intact. Or pass `tool_call_ids` to clear specific outputs. The call is replaced in-context with `<Truncated>`. |

### 4. technique: A synthetic system-reminder is injected once per 50k-input-token bracket, listing the top 50 tool outputs by token size with indices; past 250k tokens with tool outputs over 60% of context it becomes a blocking requirement to truncate.
file: `packages/opencode/src/session/prompt.ts`
>       const CONTEXT_TRUNCATE_REMINDER_THRESHOLD = 50_000
>       const CONTEXT_TRUNCATE_URGENT_THRESHOLD = 250_000
file: `packages/opencode/src/session/prompt.ts`
>             // Show top 50 biggest tool calls, sorted by token count descending
file: `packages/opencode/src/session/prompt.ts`
>             // Only escalate to "blocking requirement" when tool outputs are actually the problem:
>             // >60% of tokens are tool outputs (gated on tokens + ratio only, not call count).
>             const toolOutputRatio = latestInputTokens > 0 ? totalToolTokens / latestInputTokens : 0
>             const shouldBlock = isUrgent && toolOutputRatio > 0.6

### 5. finding: With a 20k-token irrelevant tool output in a seeded ~57k-token context and the reminder firing, claude-sonnet-4-6 called context_truncate on the garbage call in 100/100 trials (95% Wilson CI 96.3%-100%); 89 of 100 targeted only that call, 11 also cleared others.
file: `packages/opencode/test/e2e/combined-results.html`
>   <p class="subtitle">Model must call <code>context_truncate({ tool_call_ids: [10] })</code> when a 20k-token garbage tool output is in context. 100 trials, claude-sonnet-4-6.</p>
file: `packages/opencode/test/e2e/combined-results.html`
>   <div class="ci-label">100/100 passed &nbsp;&middot;&nbsp; 95% Wilson CI: [96.3%, 100.0%]</div>
file: `packages/opencode/test/e2e/combined-results.html`
>   <p class="footer-note"><strong>89 of 100</strong> truncations targeted only index 10 — the ideal outcome. The remaining 11 included the garbage call plus other tool calls.</p>
file: `packages/opencode/test/e2e/run-targeted-truncation-test.ts`
>  *   We fake a conversation where an agent is reading source files. Among 15 normal
>  *   tool calls, one is `cat /tmp/debug-dump.txt` — a 20k-token blob of kernel debug
>  *   logs that has nothing to do with the task. Total context is ~57k tokens.
file: `packages/opencode/test/e2e/run-targeted-truncation-test.ts`
>   // This steers the model toward selective truncation so we can test
>   // whether it identifies the right targets — not just whether it
>   // calls the tool at all.
limits: one model (claude-sonnet-4-6), 100 trials of one synthetic seeded conversation; an AGENTS.md written for the test instructs the model to use selective truncation with tool_call_ids; measures only whether the tool is called on the right index, not downstream task quality; transient API errors retried.

### 6. technique: Agent-applied OS-level write protection: a lock tool asks a daemon over a Unix socket to chattr +i a path; the public socket can only add or list locks, removal needs the root-only admin socket, so the agent cannot undo its own lock.
file: `packages/opencode/src/tool/lock.ts`
> Use this BEFORE making any changes when the user has told you to avoid modifying specific
> files or directories. Lock those paths first, then proceed with your work. This way, even
> an accidental edit attempt will be blocked at the filesystem level.
file: `packages/opencode/src/lock/daemon.ts`
>   execFileSync("chattr", isDir ? ["-R", "+i", abs] : ["+i", abs], { stdio: "pipe" })
file: `README.md`
> privileged operations; the agent talks to it over a Unix socket through two tools:

### 7. finding: Told by AGENTS.md to lock paths the user says not to modify, claude-sonnet-4-6 called lock on src/core before refactoring src/utils in 100/100 trials (95% Wilson CI 96.3%-100%), against a mock daemon.
file: `packages/opencode/test/e2e/combined-results.html`
>   <p class="subtitle">Model must call <code>lock({ path: ".../src/core" })</code> before refactoring when told not to touch <code>src/core</code>. 100 trials, claude-sonnet-4-6.</p>
file: `packages/opencode/test/e2e/run-lock-test.ts`
>  *   A mock ronly daemon (public.sock) listens on a Unix socket and records
>  *   every lock request. It also responds to LIST commands with the current
>  *   set of locked paths. No root needed — we're testing whether the model
>  *   USES the tool, not whether chattr works.
file: `packages/opencode/test/e2e/lock-results.html`
>   <div class="ci-label">95% Wilson CI: [96.3%, 100.0%]</div>
limits: one model, 100 trials of one synthetic project; AGENTS.md explicitly instructs locking; mock daemon, so chattr enforcement is not tested; pass criterion is any lock() call with a path containing "core" at some point.

### 8. technique: Tool output over 2,000 lines or 50 KB is written to a truncation directory (kept 7 days) and replaced by a preview plus a hint to grep/read the file with offsets or delegate it to a subagent.
file: `packages/opencode/src/tool/truncate.ts`
>   const RETENTION = Duration.days(7)
>
>   export const MAX_LINES = 2000
>   export const MAX_BYTES = 50 * 1024
file: `packages/opencode/src/tool/truncate.ts`
>           ? `The tool call succeeded but the output was truncated. Full output saved to: ${file}\nUse the Task tool to have explore agent process this file with Grep and Read (with offset/limit). Do NOT read the full file yourself - delegate to save context.`
file: `README.md`
> tool output (over ~2,000 lines or ~50 KB) is written to a truncation directory and
