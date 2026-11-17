---
repo: nanocoai__nanoclaw
url: https://github.com/nanocoai/nanoclaw
commit: acc2b1c8f52a954368cfaf04b61c32f9a1efc280
studied: 2026-11-16
files_read: [README.md, docs/memory.md, docs/scheduled-tasks.md, docs/architecture.md, docs/SECURITY.md, docs/agent-runner-details.md, docs/skill-directives.md, container/agent-runner/src/memory/context.ts, container/agent-runner/src/memory/session-hook.ts, container/agent-runner/src/compact-instructions.ts, container/agent-runner/src/scheduling/task-script.ts, container/agent-runner/src/harness-tag-strip.ts, container/agent-runner/src/browser-trust.ts, src/cli/resources/tasks.ts, src/modules/scheduling/recurrence.ts, src/modules/scheduling/create.ts, src/egress-lockdown.ts, src/gateway-approval-coordinator.ts, container/agent-runner/src/memory/templates/system/definition.md, container/agent-runner/src/memory/templates/index.md, container/agent-runner/src/mcp-tools/core.instructions.md, container/agent-runner/src/mcp-tools/agents.instructions.md, container/agent-runner/src/mcp-tools/self-mod.instructions.md, container/agent-runner/src/mcp-tools/scheduling.instructions.md, container/CLAUDE.md, src/modules/approvals/agent.md, src/modules/self-mod/agent.md, src/modules/interactive/agent.md, container/agent-runner/src/mcp-tools/self-mod.ts, container/agent-runner/src/poll-loop.ts, container/agent-runner/src/formatter.ts, container/agent-runner/src/destinations.ts, container/agent-runner/src/cross-session-echo.test.ts, container/agent-runner/src/providers/claude.ts, container/agent-runner/src/provider-contracts/verifier.ts, container/agent-runner/src/provider-contracts/exchange-archive.ts, docs/isolation-model.md, docs/skill-guidelines.md, docs/skills-model.md, docs/SDK_DEEP_DIVE.md, docs/SPEC.md, docs/gateway-seam.md, scripts/skill-apply.ts, .claude/skills/learn/SKILL.md, container/skills/self-customize/SKILL.md]
deepened: 2026-11-16
---
A personal assistant host that routes chat messages to per-session agent containers (Claude Agent SDK by default, other providers pluggable), with file-based agent memory, scheduled tasks and a credential gateway in front of all outbound traffic.

## Items

### 1. technique: Only two memory files (index plus memory-behaviour definition) are injected, each capped at 16_000 characters with a "slim this file" truncation notice, and only when a fresh context window starts, never on resume.
file: `container/agent-runner/src/memory/context.ts`
> export const MEMORY_FILE_BUDGET_CHARS = 16_000;
> export const MEMORY_TRUNCATION_NOTICE = '[truncated: slim this file and move detail into linked memory files]';
file: `container/agent-runner/src/memory/session-hook.ts`
> /** Return memory only when a provider is establishing a new context window. */
> export function memoryContextForSessionStart(source: MemorySessionStartSource, baseDir?: string): string | undefined {
>   return source === 'resume' ? undefined : renderMemorySection(baseDir);
> }
file: `docs/memory.md`
> Only those two files are injected, and each is capped at 16k characters (a
> truncation notice tells the agent to slim the file). For anything deeper, the
> agent follows links from the index and reads the files directly. This keeps
> the always-loaded footprint small no matter how large memory grows.

### 2. technique: A PreCompact hook tells the summarizer to keep routing XML attributes and to end with a verbatim delivery reminder; providers without a compaction hook re-inject the same sentences after compaction.
file: `container/agent-runner/src/compact-instructions.ts`
> 'Preserve the following in the compaction summary:',
file: `container/agent-runner/src/compact-instructions.ts`
>     '   The message content can be summarized if long, but the XML tags and attributes must remain.',
file: `container/agent-runner/src/compact-instructions.ts`
>     '<system>The conversation was just compacted into a summary. Delivery instructions can be lost in ' +
>     `that summary, so as a reminder: ${buildDeliverySentences(names, taskId).join(' ')}</system>`

### 3. technique: Scheduled tasks can carry a bash gate script (30 s timeout, 1 MB output cap) whose last stdout line decides whether to wake the model; a false decision costs zero tokens.
file: `container/agent-runner/src/scheduling/task-script.ts`
> const SCRIPT_TIMEOUT_MS = 30_000;
> const SCRIPT_MAX_BUFFER = 1024 * 1024;
file: `src/cli/resources/tasks.ts`
>         `  wakeAgent=false marks the run handled without waking the agent (zero tokens);\n` +
>         `  wakeAgent=true wakes the agent with data attached to the prompt.\n` +

### 4. technique: Ungated recurring tasks above 4 fires per day are refused; failing gate scripts back off 2, 4, 8... up to 60 minutes and the series auto-pauses after 8 consecutive failures.
file: `src/modules/scheduling/create.ts`
> export const MAX_DAILY_FIRES = 4;
file: `src/modules/scheduling/recurrence.ts`
> const SCRIPT_FAIL_PAUSE_CAP = 8;
> const SCRIPT_BACKOFF_CAP_MIN = 60;
file: `src/modules/scheduling/recurrence.ts`
> /** 2, 4, 8, 16, 32, 60, 60… minutes for fails = 1, 2, 3… */

### 5. technique: Optional egress lockdown puts agent containers on a Docker --internal network where the credential gateway is the only reachable hop, and refuses to spawn rather than fall back to open egress.
file: `src/egress-lockdown.ts`
>  * Agents run on a Docker `--internal` network (no internet route) with the
>  * gateway attached as host.docker.internal, so the injected proxy is the only
>  * reachable hop. Non-root, no NET_ADMIN — the agent can't undo it.
>  *
>  * Fail-fast: when the flag is on but the network/gateway can't be set up, throw
>  * rather than silently spawn an agent with open egress.
file: `docs/SECURITY.md`
> **Default: egress is open.** Lockdown is **off** unless you opt in; by default

### 6. instance: Agents never hold real credentials; a gateway injects them per request at the network boundary, and human approval of held requests denies on every failure path. (unmeasured)
file: `docs/SECURITY.md`
> Real API credentials **never enter containers**. Outbound requests are proxied
> through a **credential gateway** that injects them at the network boundary.
file: `docs/SECURITY.md`
> the card, authorize the click, expire on deadline. Every failure path denies;
> none approves on error.

### 7. technique: Outbound agent text is stripped of a trailing run of leaked tool-call tags (invoke, parameter, function_calls), anchored to the end so text discussing the tags is untouched.
file: `container/agent-runner/src/harness-tag-strip.ts`
>  * Trailing run of orphan harness tags. The model occasionally leaks spurious
>  * tool syntax (e.g. `<invoke name="Bash">` or `</parameter>`) at the very end
>  * of a <message> body, and it reaches the user verbatim.
file: `container/agent-runner/src/harness-tag-strip.ts`
>   /(?:\s*<\/?(?:parameter|invoke|function_calls|function_results|dispatch)(?:\s+[^<>]*?)?\s*>)+\s*$/i;

### 8. instance: Agent system actions go out as structured rows the host validates and executes deterministically, not as natural language, over two single-writer SQLite files per session. (unmeasured)
file: `docs/architecture.md`
> **System actions:** The agent uses MCP tools (register group, reset session, schedule task, etc.). The agent-runner handles these tool calls and writes a structured, deterministic messages_out row with `kind: 'system'`. This is not natural language — it's a programmatic, structured payload that the host processes deterministically. Host validates permissions, executes, and writes the result back as a `system` messages_in row.

### 9. technique: Only text inside `<message to="name">` blocks is delivered; bare text is scratchpad. Unwrapped final text gets one wrap-nudge; if tools already sent, the nudge quotes up to 3 sends clipped to 200 characters so the model can answer done.
file: `container/agent-runner/src/poll-loop.ts`
>  * Parse the agent's final text for <message to="name">...</message> blocks
>  * and dispatch each one to its resolved destination. Text outside of blocks
>  * (including <internal>...</internal>) is scratchpad — logged but not sent.
>  *
>  * The agent must always wrap output in <message to="name">...</message>
>  * blocks, even with a single destination. Bare text is scratchpad only.
file: `container/agent-runner/src/poll-loop.ts`
> const INFORMED_NUDGE_QUOTE_MAX = 200;
> const INFORMED_NUDGE_ROWS_MAX = 3;
file: `container/agent-runner/src/poll-loop.ts`
>  * Wrap-nudge after tool sends plus an unwrapped final text. The rows can't
>  * tell an "on it" from the full reply, so show the model both and let it
>  * answer `<internal>done</internal>` or send only what is missing. Quoting

### 10. technique: A turn woken only by failure notices sends no failure notice of its own, so agent-to-agent or self-addressed failure chains stop after one notice.
file: `container/agent-runner/src/poll-loop.ts`
>  * Does a failure on this route get a notice? Task runs report through their
>  * run log. A turn woken only by failure notices sends none, so an a2a or
>  * self-addressed failure chain stops after one notice.

### 11. technique: Messages copied in from the same agent's other sessions are rendered as `<cross-session-context>` ambient blocks that never route replies, never count as commands and never trigger a turn on their own.
file: `container/agent-runner/src/formatter.ts`
>  * channel_type marking cross-session context copies (accumulate fan-out from
>  * the agent group's other sessions). Echo rows are ambient context only: they
>  * never provide reply routing, never count as commands, and render as
>  * <cross-session-context> blocks.
file: `container/agent-runner/src/cross-session-echo.test.ts`
>  * - never count as commands (a copied "/clear" is inert);
>  * - never trigger on their own (accumulate gate regression).

### 12. technique: The SDK is driven with a push-based AsyncIterable prompt, so new inbound messages stream into the live session and background subagents survive the first result; every result is captured, not just the first.
file: `docs/SDK_DEEP_DIVE.md`
> nanoclaw always uses the `AsyncIterable` form. Its `MessageStream` class is a
> push-based async iterable: `push(text)` enqueues an `SDKUserMessage`, `end()`
> closes it. This is how new inbound messages are streamed into a live session
> instead of spawning a fresh CLI per message, and it keeps the CLI alive so
> long-running background subagents aren't cut off when the first `result` arrives.
file: `docs/SDK_DEEP_DIVE.md`
> Every `result` is meaningful — capture each one, not just the first.
file: `container/agent-runner/src/providers/claude.ts`
>  * Push-based async iterable for streaming user messages to the Claude SDK.

### 13. technique: For providers whose harness keeps no transcript, each exchange is appended to a per-thread Markdown file in `conversations/`, which the agent is told to search to recall earlier sessions.
file: `container/agent-runner/src/provider-contracts/exchange-archive.ts`
>  * Per-thread conversation archive for providers whose harness keeps no
>  * on-disk transcript. A runtime contract's `history.afterExchange` calls
>  * `archiveProviderExchange`; the plan is pure, so every caller writes the
>  * same format.
file: `container/CLAUDE.md`
> The `conversations/` folder in your workspace holds searchable transcripts of past sessions with this group. Use it to recall prior context when a request references something that happened before. For structured long-lived data, prefer dedicated files (`customers.md`, `preferences.md`, etc.); split any file over ~500 lines into a folder with an index.

### 14. technique: Skill install steps carry machine directives a deterministic engine applies; any step it cannot do bounces to the agent with the surrounding prose (never to the human, never an abort), and removal is derived from the apply journal.
file: `scripts/skill-apply.ts`
> // The agent is always the top-level applier; this engine is the deterministic
> // accelerator it delegates to. Anything the engine can't do bounces back to the
> // AGENT (which reads the same prose and applies it, the way skills work today) —
> // never to the human, and never as a hard abort. The human is in the loop only
file: `scripts/skill-apply.ts`
> // Remove is derived from the journal — no hand-written REMOVE.md.
file: `docs/skill-guidelines.md`
> - **Prose-primary.** With the fences stripped, the SKILL.md reads as a normal skill; an agent following only the prose performs the same install. The prose never mentions the apply engine, the setup wizard, or programmatic application — narrating the tooling breaks the degrade path.

### 15. instance: The memory-behaviour file is itself editable by the agent; it tells the agent to store the generalisation rather than the episode and to re-read specific facts before answering from memory (unmeasured)
file: `container/agent-runner/src/memory/templates/system/definition.md`
> This file defines how your persistent memory works, and it is yours to improve.
file: `container/agent-runner/src/memory/templates/system/definition.md`
> Remember the approach, not the instance. When something seems worth keeping,
> ask yourself what it is an instance of. If the user disliked the wording of one
> post, the durable fact is probably a style preference, not that post; when it
file: `container/agent-runner/src/memory/templates/system/definition.md`
> nearest index. Before answering from memory, read the relevant index or file
> instead of guessing; re-read specific facts (dates, numbers, identifiers) even
> when you think you remember. If memory is missing or uncertain, say so and

### 16. instance: Two kinds of sub-agent with a stated choice rule: persistent companion agents with their own memory and workspace, versus the stateless SDK Agent tool for one-off lookups (unmeasured)
file: `container/agent-runner/src/mcp-tools/agents.instructions.md`
> The right frame is: does this agent need its own memory and context that builds over time, or does it need to work independently without blocking your turn? Either is a good reason to spawn one.
file: `container/agent-runner/src/mcp-tools/agents.instructions.md`
> - **One-off lookups or short tasks** — use the SDK `Agent` tool instead. It's stateless, spins up and completes in one shot, and leaves no persistent footprint.

### 17. technique: Agent self-modification (package install, MCP server add) goes through admin approval; package names must match strict regexes, at most 20 per request, and a denied request must not be retried automatically.
file: `container/agent-runner/src/mcp-tools/self-mod.ts`
> const APT_RE = /^[a-z0-9][a-z0-9._+-]*$/;
> const NPM_RE = /^(@[a-z0-9][a-z0-9._-]*\/)?[a-z0-9][a-z0-9._-]*$/;
> const MAX_PACKAGES = 20;
file: `src/modules/approvals/agent.md`
> If denied, you'll get a chat message telling you the request was rejected. Do not retry automatically; explain to the user what was denied.

### 18. instance: Changes to the agent's own source code are delegated to a separate builder agent, which must refuse tasks over 200 new or 150 modified lines and report changed files back (unmeasured)
file: `container/skills/self-customize/SKILL.md`
> For anything that requires editing source files (your own code, Dockerfile, etc.), **do not edit directly** — delegate to a builder agent. This gives the user a reviewable boundary and keeps your main session focused.
file: `container/skills/self-customize/SKILL.md`
> - **Diff size limits.** Reject any change that exceeds 200 new lines or 150 modified lines in a single task. If the change is larger, push back and ask for it to be split into smaller tasks.

### 19. instance: The blocking ask-user tool is reserved for picking among concrete options; yes/no confirmations whose safe default is "no" should proceed and let the user interrupt (unmeasured)
file: `src/modules/interactive/agent.md`
> Use `ask_user_question` when you need the user to pick from a small set of concrete options and you can't infer a reasonable default. This is a **blocking** call — your turn pauses until the user clicks or the timeout expires.
file: `src/modules/interactive/agent.md`
> - Yes/no confirmations where "no" is the safe default — just proceed and let the user interrupt.

### 20. instance: The agent may report an account connection only after a credentialed request succeeds, must not invent authorization links, and is told a bare 403 does not say which layer denied it (unmeasured)
file: `container/CLAUDE.md`
> Report success only after a credentialed request succeeds. Present a gateway's
> actual `connect_url` when one is returned. If setup requires the operator console,
> explain that step accurately; do not invent an authorization link or promise
> that a pending request has completed. A bare 403 does not identify whether the
> destination, credential grant, explicit policy, or upstream service denied it.

### 21. instance: Channels that share an agent share its memory, so information crosses between them; any confidentiality boundary between participants requires a separate agent with its own memory (unmeasured)
file: `docs/isolation-model.md`
> If different people are involved → separate agent groups. Information will cross-pollinate through agent memory if you don't.

### 22. instance: A `/learn` skill distils a reusable skill from a path, URL, notes or the current conversation, keeps the gotchas as the most valuable part, and refines an existing skill in place with dedupe (unmeasured)
file: `.claude/skills/learn/SKILL.md`
> - **Conversation:** re-read what was actually done — the commands, the gotchas, the decisions — and keep the parts that generalize.
file: `.claude/skills/learn/SKILL.md`
> - **Dedupe** — don't append a near-duplicate step or a second gotcha that says the same thing.
file: `.claude/skills/learn/SKILL.md`
> - The most valuable content is the **gotchas**, not the happy path.

### 23. instance: Credential-gateway outages close session admission (fail-closed) but the host keeps resubscribing with backoff, because a host that permanently refuses to spawn silently drops every message (unmeasured)
file: `docs/gateway-seam.md`
> This matters more than it looks. Closure is fail-closed by design — a session
> whose credentials cannot be authorized must not run — but it must not be
> terminal. A host that stays up while permanently refusing to spawn anything
> drops every user message with only a log line to show for it, which is strictly
> worse than crashing, because nothing restarts it.
