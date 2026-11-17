---
repo: jonwiggins__optio
url: https://github.com/jonwiggins/optio
commit: 7d6183bf524ce771303b3ab46ca5db5006a16d2d
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, AGENTS.md, docs/prompts.md, docs/reconciliation.md, docs/persistent-agents.md, docs/feature-lists.md, docs/controller-mcp.md, packages/shared/src/prompt-template.ts, packages/shared/src/error-classifier.ts, packages/shared/src/controller-tools.ts, packages/shared/src/types/persistent-agent.ts, packages/shared/src/reconcile/reconcile-repo.ts, packages/shared/src/reconcile/reconcile-persistent-agent.ts, apps/web/src/lib/persistent-agent-defaults.ts, apps/api/src/services/run-attachment.ts, apps/api/src/services/reconcile-snapshot.ts, apps/api/src/services/agent-environment-service.ts]
---
Self-hosted orchestration layer for coding agents (Claude Code, Codex, Gemini, etc.) running in Kubernetes pods or on paired machines: issue-to-PR tasks, scheduled jobs, event-triggered runs and long-lived message-driven "persistent agents", all driven by a Kubernetes-style reconciler.

## Items

### 1. technique: Agent-run state is decided by a pure function over a frozen world snapshot; the executor applies one typed action under compare-and-swap, and a lost CAS re-enqueues a fresh pass instead of retrying stale data.
file: `docs/reconciliation.md`
> A snapshot is frozen — once read, the decision function only sees that point-in-time view, and the executor's CAS check refuses to write if the row moved underneath it. A failed CAS re-enqueues the job for a fresh pass rather than retrying with stale data.
file: `packages/shared/src/reconcile/reconcile-persistent-agent.ts`
> export function reconcilePersistentAgent(snapshot: WorldSnapshot): PersistentAgentAction {

### 2. technique: CI failure, merge conflicts or requested review changes on an agent's PR auto-resume the agent, capped by a per-repo auto-resume count (default 10); past the cap the task goes to needs_attention for a human.
file: `packages/shared/src/reconcile/reconcile-repo.ts`
> const autoResumeAllowed =
>     snapshot.settings.autoResume &&
>     canResume &&
>     snapshot.settings.recentAutoResumeCount < snapshot.settings.maxAutoResumes;
file: `apps/api/src/services/reconcile-snapshot.ts`
> parseIntEnv("OPTIO_MAX_AUTO_RESUMES", 10),
file: `docs/reconciliation.md`
> | `OPTIO_MAX_AUTO_RESUMES`          | `10`              | Cap on `auto_resume_*` events between manual actions     |

### 3. technique: Agent output goes to an append-only ndjson file; any API instance can re-attach via a 60 s lease renewed every 20 s, storing log batches with the byte offset in one transaction, and recording spend once at settle.
file: `docs/reconciliation.md`
> - **Hold.** The job that claims a run (its state-machine claim) takes the lease and renews it every 20 s; a lease lasts 60 s. `attached_by` names the **hold**, not just the instance (`<instance>/<nonce>`), and every write of the columns is a CAS on it — so an old attempt's job and a new attempt's job on the same instance are never mistaken for each other. A renewal that matches nothing means the run was taken or queued again: the stream is severed at once and the worker returns.
file: `docs/reconciliation.md`
> - **Settle.** When the agent exited and its output is consumed, `settleRun` records `exec_state = exited` with the run's spend in the same statement, iff this hold has the run and nobody recorded the exit before — so cost is added once, whoever finishes the run. An instance that attaches to a run whose exit was recorded but whose state never moved finishes it without adding the spend again. A settle (or a stream) that lost the run tells `taken` (another hold has the same agent) from `reset` (the run was queued again, or a new attempt started): a reset job gives its pod slot back. The attached instance then removes the run directory, reading the tail of the agent's stderr in the same exec (a warning in the log; a failed, lost or silent run's error message carries it).
file: `apps/api/src/services/run-attachment.ts`
> export const ATTACH_LEASE_MS = parseIntEnv("OPTIO_ATTACH_LEASE_MS", DEFAULT_ATTACH_LEASE_MS);

### 4. technique: Messages between users, agents, systems and webhooks are injected into a turn's prompt as one uniform delimited JSON envelope carrying a typed sender id, so the receiving agent handles all inputs the same way.
file: `packages/shared/src/types/persistent-agent.ts`
> // Wire format used when injecting messages into a turn's prompt. Same-shape
> // across user, agent, and system senders so the receiving agent can handle
> // them uniformly. Mirrors Scion's structured message block.
file: `packages/shared/src/types/persistent-agent.ts`
> export function formatMessageEnvelope(envelope: PersistentAgentMessageEnvelope): string {
>   return [
>     PERSISTENT_AGENT_MESSAGE_BEGIN,
>     JSON.stringify(envelope),
>     PERSISTENT_AGENT_MESSAGE_END,
>   ].join("\n");
> }

### 5. instance: Long-lived agents get continuity without session resume: each turn is a fresh invocation fed a constant system prompt, the drained inbox, and a persistent workspace where the agent keeps its own MEMORY.md. (unmeasured)
file: `docs/persistent-agents.md`
> PAs do not (yet) use native CLI session-resume across turns. Each turn is a
> fresh agent invocation, with three sources of continuity:
> 
> 1. **System prompt + agents.md** — constant across all turns.
> 2. **Drained inbox messages** — assembled into the turn's prompt.
> 3. **`/workspace/`** — pod-local filesystem. Sticky/always-on lifecycle
>    modes preserve files across turns; `on-demand` does not. Pattern:
>    agent maintains its own `MEMORY.md`, journals, etc. (see Chronicler in
>    the demo).

### 6. technique: Persistent agents that fail 3 consecutive turns (default) move to a failed state requiring manual resume; successful turns reset the counter.
file: `docs/persistent-agents.md`
> - After `consecutive_failure_limit` (default 3), the PA transitions to
>   `failed` and requires manual `resume` from the UI.
file: `packages/shared/src/reconcile/reconcile-persistent-agent.ts`
>  * Failures past `consecutiveFailureLimit` route to FAILED (manual resume).

### 7. technique: The task body is written to a file in the worktree and the prompt only points at it; untrusted titles interpolated into shell commands in the prompt are collapsed to one line and escaped.
file: `packages/shared/src/prompt-template.ts`
> export const TASK_FILE_PATH = ".optio/task.md";
file: `packages/shared/src/prompt-template.ts`
> export function shellSafeTitle(title: string): string {
>   return title
>     .replace(/\s+/g, " ")
>     .trim()
>     .replace(/[\\"$`]/g, (c) => `\\${c}`);
> }

### 8. instance: Prompts fence concurrent agents into their own scope (no listing other PRs, ignore other agents' branches, stay in the worktree) and tell the coder to stop after opening the PR because the orchestrator owns CI and review. (unmeasured)
file: `packages/shared/src/prompt-template.ts`
> You are task {{TASK_ID}} working on branch {{BRANCH_NAME}}. Other tasks may be running
> concurrently on this same repository — each on its own branch. You MUST stay in scope:
file: `packages/shared/src/prompt-template.ts`
> 7. After opening the PR, you are done. Do NOT wait for CI checks or monitor them.
>     The orchestration system handles CI monitoring and code review automatically.

### 9. technique: A review agent writes its verdict as a JSON draft file instead of posting; the orchestrator reads it, refusing symlinks and capping it at 262144 bytes, and the path is cleared before the agent runs.
file: `packages/shared/src/prompt-template.ts`
> - Do NOT submit the review to GitHub. Do NOT run \`gh pr review\`. Only write your findings to a file.
file: `apps/api/src/services/run-attachment.ts`
> const REVIEW_DRAFT_MAX_BYTES = 262144;
file: `apps/api/src/services/run-attachment.ts`
>  * The review draft the agent wrote in its worktree. Best-effort: "" when
>  * there is none — or when the file, or its directory, is a symlink: the
>  * agent (or the repo's content) could otherwise point the reader at any file
>  * in the pod. The worktree's setup removed whatever was at the path before
>  * the agent ran (`clearFiles`), so a file read here is the agent's.

### 10. technique: Agents get the orchestrator's own control tools via MCP only when a run opts into "read" or "manage" (default off), with a token scoped to that run, kind, workspace and owner.
file: `apps/api/src/services/agent-environment-service.ts`
>     (access === "read" || access === "manage")
file: `apps/api/src/services/agent-environment-service.ts`
>         OPTIO_MCP_TOKEN: await issueControllerToken({
>           kind: input.controllerRunKind,
>           id: input.runId,
>           workspaceId: input.workspaceId,
>           ownerUserId: input.ownerUserId,
>           access,
>         }),
file: `docs/controller-mcp.md`
> Shell-only work and untrusted review workers receive no controller credential.

### 11. technique: Run failures are pattern-classified into categories with a remedy and a retryable flag, so permanent failures (bad credentials, secondary rate limits) are not blindly retried.
file: `packages/shared/src/error-classifier.ts`
>         "Stop retrying immediately. Wait at least 60 seconds (honor the Retry-After header if present) " +
>         "before further GitHub writes, and reduce concurrent agents/auto-resumes if it recurs.",
>       retryable: false,
