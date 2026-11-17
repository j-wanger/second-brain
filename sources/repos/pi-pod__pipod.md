---
repo: pi-pod__pipod
url: https://github.com/pi-pod/pipod
commit: 41939acb4eacd107417cdedf9f086afb623b8903
studied: 2026-11-16
files_read: [README.md, AGENTS.md, cli/docs/sandbox-cost-controls.md, cli/docs/workspace-seeding.md, cli/docs/extension-aux-bridge.md, server/docs/image-prompts.md, sandbox/docs/shadow-observations.md, cli/src/client/runtime/extension-model-registry.ts, server/src/server/gateway/activity.ts, server/src/server/workers/reaper.ts, server/src/server/pods/skill.ts]
---
pi pod is a self-hosted system for running the pi coding agent in remote sandboxes ("pods") driven from a CLI or phone apps: a control plane (REST API, session gateway, lifecycle workers, Postgres), a multi-tenant sandbox service, and clients.

## Items

### 1. technique: Idle-stop of an agent sandbox is driven by semantic agent work state (agent streaming, compaction, running background subagents) plus a work lease, not by channel traffic; a busy co-located child keeps its host awake
file: `server/src/server/gateway/activity.ts`
> /**
>  * Machine traffic is evidence that a channel is alive, not that a detached pod is in use.
>  * Carrier-independent policy keeps bootstrap/replay chatter from moving either idle clock.
>  */
file: `server/src/server/gateway/activity.ts`
> export function isWorkActive(state: WorkState): boolean {
>   return state.agentActive || state.compactionActive || state.backgroundAgents > 0;
file: `server/src/server/workers/reaper.ts`
>              AND (work_lease_until IS NULL OR work_lease_until <= now())
file: `cli/docs/sandbox-cost-controls.md`
> - **Retention:** 15 minutes of genuine inactivity stops a pod (waiting on a model,
>   dialog, network, or detached build is not idle); 60 stopped minutes archives it.

### 2. technique: Local extensions get a model-registry facade whose completions run inside the sandbox; credential-returning methods throw, only text system prompt and messages cross, and calls are capped at 4 concurrent with per-call deadlines
file: `cli/src/client/runtime/extension-model-registry.ts`
>  * - Anything that would leak pod credentials (`getApiKeyAndHeaders`, `getProviderAuth`,
>  *   `getApiKeyForProvider`) or mutate pod-side providers (`registerProvider`, …) throws
>  *   an explained error. Arbitrary API transparency is impossible across this boundary;
>  *   the facade says exactly where the boundary is instead of half-working.
file: `cli/src/client/runtime/extension-model-registry.ts`
>  * Ownership/limits: at most {@link AUX_CLIENT_CONCURRENCY} aux completions are in flight
>  * per launcher session (fast `aux_busy` failure, never silent queueing); every call has
>  * its own deadline (default 60s, cap 5min) and its own AbortSignal, which cancels only
>  * that call — never the main turn. Disconnect and session replacement reject/abandon
>  * pending calls through the transport's lifecycle invalidation; the gateway owns the
>  * pod-side cancel. Payloads are bounded (system prompt, message count/size, max tokens)
>  * so a rogue extension cannot turn the pod into an open relay.
file: `cli/src/client/runtime/extension-model-registry.ts`
> export const AUX_CLIENT_CONCURRENCY = 4;

### 3. instance: Seeding an agent sandbox prefers cloning the exact pushed HEAD and falls back to an archive; a host git token is forwarded only after explicit consent, used once, and never written to pod files, logs or metadata (unmeasured)
file: `cli/docs/workspace-seeding.md`
> - **You are asked before a token is forwarded.** `--yes` approves the prompt; declining, or a
>   non-interactive launch without `--yes`, sends an archive instead.
file: `cli/docs/workspace-seeding.md`
> - The token travels once in the clone request body, is used for that clone, and is never
>   written to pod metadata, resolved configuration, audit rows, command arguments, logs, or
>   files inside the pod. SSH keys are never forwarded.

### 4. instance: The agent is told to co-locate subagents on the same machine and checkout for parallel work, and to launch a separate sandbox only when work needs its own image, egress, resources or must not touch the workspace; shared-writer discipline is left to the agent (unmeasured)
file: `server/src/server/pods/skill.ts`
> - **Co-locate** for subagents and parallel work on *this* checkout: workers share the
>   filesystem, start in seconds, cost nothing extra, and the user can open them natively.
> - **Real child pod** when the work needs isolation: a different image, its own egress, its own
>   resources, or code you do not want touching this workspace.
file: `server/src/server/pods/skill.ts`
> - **Shared-writer discipline is yours**: two agents editing one checkout behave like two
>   terminals in one repo. Use git worktrees or split the work when that matters.

### 5. instance: Durable session transcripts keep only image descriptors (MIME type and size), not pixels, with per-turn image limits enforced before dispatch to the agent (unmeasured)
file: `server/docs/image-prompts.md`
> - 8 images per turn, 8 MiB decoded per image.
file: `server/docs/image-prompts.md`
> Durable `user_prompt` events contain only image descriptors (`images: [{mimeType, bytes}]`), not image pixels. Clients can retain local previews for their own sent turns and show attachment placeholders on replay or other devices. Other Pi transcript events keep their existing persistence behavior.
