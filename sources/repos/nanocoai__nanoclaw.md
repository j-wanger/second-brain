---
repo: nanocoai__nanoclaw
url: https://github.com/nanocoai/nanoclaw
commit: acc2b1c8f52a954368cfaf04b61c32f9a1efc280
studied: 2026-11-16
files_read: [README.md, docs/memory.md, docs/scheduled-tasks.md, docs/architecture.md, docs/SECURITY.md, docs/agent-runner-details.md, docs/skill-directives.md, container/agent-runner/src/memory/context.ts, container/agent-runner/src/memory/session-hook.ts, container/agent-runner/src/compact-instructions.ts, container/agent-runner/src/scheduling/task-script.ts, container/agent-runner/src/harness-tag-strip.ts, container/agent-runner/src/browser-trust.ts, src/cli/resources/tasks.ts, src/modules/scheduling/recurrence.ts, src/modules/scheduling/create.ts, src/egress-lockdown.ts, src/gateway-approval-coordinator.ts]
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
