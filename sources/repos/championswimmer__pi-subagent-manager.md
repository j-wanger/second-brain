---
repo: championswimmer__pi-subagent-manager
url: https://github.com/championswimmer/pi-subagent-manager
commit: 30986c30ad45cb26ccd591e9b79b24252fcb7d8e
studied: 2026-11-16
files_read: [README.md, docs/async-lifecycle.md, docs/threads.md, docs/research-researcher-workflow.md, docs/research-model-audit-2026-10.md, src/index.ts, src/orch/prompt.ts, src/orch/tools.ts, src/orch/paths.ts, src/orch/runtime.ts, src/orch/inherited-tools.ts, src/orch/manager.ts]
---
An extension for the Pi coding agent that lets the main agent spawn, watch, steer, pause and resume named sub-agents in a path-addressed tree, foreground or detached, with depth and concurrency limits and batched completion wake-ups.

## Items

### 1. technique: A forked child's context is a frozen copy of its lexical parent's conversation with the parent's system prompt removed, errored or aborted assistant turns dropped, and only matched tool-call/tool-result pairs kept.
file: `src/orch/paths.ts`
> /** Snapshot conversation, not the parent's prompt/loadout; retain only matched tool exchanges. */
file: `src/orch/paths.ts`
> if (message.role === "system") return [];
> if (message.role === "assistant") {
> if (message.stopReason === "error" || message.stopReason === "aborted") return [];
file: `docs/threads.md`
> - **Excluded:** the parent's system prompt, unmatched tool calls/results.
> - **Frozen:** later parent turns don't change the child's context.

### 2. technique: Delegation tools get the caller's identity from a closure rather than model input, and each agent may address only its own descendants; depth and a shared concurrency cap (waiting parents count) are enforced in code.
file: `src/orch/tools.ts`
> /** All threads see the same verbs, with caller identity bound by closure, never model input. */
file: `src/orch/manager.ts`
> `${caller} may address only its descendants (not siblings, unrelated trees or ancestors)`,
file: `src/orch/manager.ts`
> throw new Error("Concurrent thread limit reached; wait for a thread to settle");
file: `src/orch/prompt.ts`
> : "You are at the maximum agent depth and cannot spawn any more subagents. Complete your assigned work yourself.";

### 3. technique: Report-only timeouts for background children: past `timeoutMs` (30000–300000) the parent gets a status event with elapsed time, tokens and recent output, but the child keeps running; the parent re-arms the timer with `agent_steer`.
file: `src/orch/tools.ts`
> "Optional report-only timeout, 30000–300000 ms (30s–5min). If the child is still running after this many ms, a status event is sent to you; the child keeps running.",
file: `src/orch/tools.ts`
> Optional timeoutMs (30000–300000; none if unset): if the child is still running after that many ms you receive an event with its status, elapsed time, tokens and recent output (the child is NOT stopped; you decide whether to wait, steer, stop it or re-arm with agent_steer timeoutMs).

### 4. technique: Completion batching: with Final Recap on, detached results wait until no detached agent (nested ones included) is still running, then one message starts a single main-agent turn; only one automatic turn is reserved at a time.
file: `src/index.ts`
> const notifications =
> limits.finalRecap && (manager?.outstandingAsync() ?? 0) === 0
> ? pendingSummaries(ctx)
> : [];
file: `src/index.ts`
> rootTurnRunning = true; // Also reserves a normal wake until agent_settled.
file: `docs/async-lifecycle.md`
> - **One automatic turn at a time:** `rootTurnRunning` reserves a requested turn until main's `agent_settled`. Results arriving during it remain pending for a follow-up. The reservation covers both ordinary wakes and completion/continuation turns.

### 5. technique: Two delegation policies in the root prompt: orchestration mode, where root only plans, assigns and synthesizes and must always spawn with wait:false, and opportunistic mode, which delegates only parallel, long or very large work.
file: `src/orch/prompt.ts`
> ? "Orchestration mode: /root only coordinates. Delegate every user task to subagents, even small or sequential tasks. Do not inspect/edit files, run commands, research, or execute task work yourself. Only plan, assign, monitor, clarify, and synthesize subagent results for the user. This restriction applies only to /root; subagents execute the work."
> : "Opportunistic mode: do ordinary tasks yourself. Delegate only when work can be parallelized, is long-running, or is very large; do not spawn agents for small, quick, straightforward tasks.";

### 6. instance: Fresh (no-history) sub-agents are recommended for adversarial review and clean-slate research, given a self-contained task without the parent's conclusions. (unmeasured)
file: `src/orch/prompt.ts`
> Use fresh agents for adversarial review or clean-slate research; give them a self-contained task without the current thread's conclusions.

### 7. technique: Child results enter the parent's context capped: tool views truncate output at 16000 characters, and full output is read in pages via `agent_output` (default 8000 characters, `nextOffset` for the rest).
file: `src/orch/tools.ts`
> if (thread.output && thread.output.length > 16000)
> return { ...thread, output: thread.output.slice(0, 16000), outputTruncated: true };
file: `src/orch/tools.ts`
> limit = params.limit ?? 8000;

### 8. technique: Children inherit the parent's tools only through a bridge that runs them in the parent's pipeline so its permission and result hooks apply; tools that cannot be bridged are refused, and tool-discovery tools are rebuilt on the child's own allowlist.
file: `src/orch/inherited-tools.ts`
> // The SDK rejects nested model-only execution. Calling its captured
> // wrapper directly would bypass root permission/result hooks. Known
> // SDK orchestrators are instead recreated locally by runtime.
file: `src/orch/runtime.ts`
> // These orchestrators must see the CHILD loadout. Forwarding root codemode would
> // let scripts discover/call tools outside the child's allow/block policy.

### 9. instance: The project's researcher-role notes say tool allowlists and prompt rules are not a sandbox: with bash allowed, prompt bans on mutation and treating fetched text as data only reduce risk and do not enforce it. (unmeasured)
file: `docs/research-researcher-workflow.md`
> These prompt instructions mitigate behavior; with unrestricted bash they do **not** provide an enforced sandbox.
file: `README.md`
> Agents share your working directory and OS permissions: **tool policies are not a sandbox**.
