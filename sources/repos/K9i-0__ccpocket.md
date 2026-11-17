---
repo: K9i-0__ccpocket
url: https://github.com/K9i-0/ccpocket
commit: eb20218f77a7ad7868dc1bb5896e04987122cfd6
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, docs/context-compaction.md, docs/codex-large-history.md, docs/usage-limit-queue.md, docs/interrupt-retract.md, docs/debug-investigation-workflow.md, .claude/agents/code-reviewer.md, packages/bridge/src/codex-history.ts, packages/bridge/src/session.ts, packages/bridge/src/websocket.ts]
---
A mobile/desktop client for Claude Code and Codex: a Bridge server on the host drives the agent CLIs/SDKs and relays sessions, approvals, history and compaction to a Flutter app over WebSocket.

## Items

### 1. technique: Tool items over 256 Ki chars in the client's history copy have strings cut to 16 Ki with a visible marker; images become placeholders; nesting past depth 20 is omitted; the model's context is untouched.
file: `packages/bridge/src/codex-history.ts`
> // These limits apply only to the Bridge's display copy, never to Codex's
> // persisted history or the model's context.
> const MAX_TOOL_ITEM_CHARS = 256 * 1024;
> const MAX_TOOL_STRING_CHARS = 16 * 1024;
> const OMITTED = "[Large tool detail omitted from Bridge history]";
> const TRUNCATED = "\n[Truncated in Bridge history]";
file: `packages/bridge/src/codex-history.ts`
>   if (depth >= 20) return OMITTED;
file: `docs/codex-large-history.md`
> Large tool outputs, arguments, diffs, and images may therefore be abbreviated in
> the reopened history. The original full data remains in Codex. This policy does
> not summarize or remove whole conversation turns.

### 2. finding: A 2.74 GB Codex rollout crashed the bridge (V8 string limit); with paginated, bounded loading the 280-turn / 20,534-item session reopened in about 5.1 s, 49.5 MB display JSON, about 680 MiB peak RSS.
file: `docs/codex-large-history.md`
> A long-running session with a 2.74 GB rollout crashed Bridge while reopening it.
file: `docs/codex-large-history.md`
> - Actual affected session: 280 turns / 20,534 source items became 30,238 history
>   messages. A direct Bridge `CodexProcess` read completed in approximately 5.1 s;
>   display JSON was approximately 49.5 MB, sampled peak RSS approximately 680 MiB.
file: `docs/codex-large-history.md`
> Turn pagination alone does not
> bound response size: an autonomous turn can contain thousands of tool items.
limits: one affected session; "These limits do not guarantee arbitrary-size sessions can be displayed."; the 64 Mi budget "is a display-data budget, not a byte or process-RSS guarantee"; checked against codex-cli 0.157.0.

### 3. technique: When the provider reports a usage limit, the next user input is held in a queue until the reset time; unknown reset re-checks after 60 s, usage lookups time out at 10 s, and a newer rejection overrides an in-flight lookup.
file: `packages/bridge/src/session.ts`
> }, retryAt === 0 ? 60_000 : Math.min(2_147_483_647, Math.max(0, retryAt - Date.now())));
file: `packages/bridge/src/session.ts`
>           timeout = setTimeout(() => reject(new Error("Usage lookup timed out")), 10_000);
file: `packages/bridge/src/session.ts`
>     } catch {
>       // Failed/unsupported usage reads never discard input or guess a reset time.
>       reset = 0;
file: `packages/bridge/src/session.ts`
>     // A newer provider rejection wins over an in-flight lookup.
>     if (session.usageLimitRevision !== previousRevision) {

### 4. technique: Retracting a just-sent prompt waits up to 3 s for its turn to start, interrupts, waits up to 15 s for it to end, and rewinds only if no visible output (non-blank text, tool_use, tool_result, permission request; thinking excluded) appeared.
file: `packages/bridge/src/websocket.ts`
> /** How long a retract waits for a just-sent prompt's turn to start. */
> const RETRACT_START_TIMEOUT_MS = 3_000;
> /** How long a retract waits for the interrupted turn to end. */
> const RETRACT_IDLE_TIMEOUT_MS = 15_000;
file: `packages/bridge/src/session.ts`
> /** Output that makes an interrupted prompt no longer retractable. */
> export function isVisibleTurnOutput(msg: ServerMessage): boolean {

### 5. instance: Compaction is shown as a boundary marker with trigger, pre/post tokens and summary, and the pre-compaction transcript stays readable on demand, because compaction never deletes the stored log (unmeasured).
file: `docs/context-compaction.md`
> Compaction never deleted messages: Claude Code keeps them in the session
> JSONL, Codex in the thread. Only the display and the live window were short.
file: `docs/context-compaction.md`
> 4. `system/compact_boundary` with `compact_metadata`
>    (`trigger`, `pre_tokens`, `post_tokens`, `duration_ms`)

### 6. instance: A per-session debug bundle packages a metadata-only event trace, history summary, repro recipe, git diff and a ready investigation prompt, so a coding agent can be handed one bug's evidence in one step (unmeasured).
file: `docs/debug-investigation-workflow.md`
> 記録形式は metadata 中心（本文全文ではなく要約）:
file: `docs/debug-investigation-workflow.md`
> - エージェント向け調査プロンプト (`agentPrompt`)

### 7. instance: The repo's agent instructions tell the coding agent to choose verification by change risk and not repeat passed checks without a new change, failure or concern (unmeasured).
file: `AGENTS.md`
> - 検証は変更範囲とリスクに応じて選ぶ。成功済みの検証は、新たな変更・失敗・未解決の懸念がなければ繰り返さない。
