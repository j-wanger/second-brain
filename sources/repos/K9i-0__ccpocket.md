---
repo: K9i-0__ccpocket
url: https://github.com/K9i-0/ccpocket
commit: eb20218f77a7ad7868dc1bb5896e04987122cfd6
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, docs/context-compaction.md, docs/codex-large-history.md, docs/usage-limit-queue.md, docs/interrupt-retract.md, docs/debug-investigation-workflow.md, .claude/agents/code-reviewer.md, packages/bridge/src/codex-history.ts, packages/bridge/src/session.ts, packages/bridge/src/websocket.ts, docs/design/pending-input-lifecycle.md, docs/design/input-delivery.md, docs/design/durable-chat-input-delivery.md, docs/design/codex-usage-limit-recovery.md, docs/design/claude-background-tasks.md, docs/design/claude-usage.md, docs/agent-teams-design.md, docs/claude-ultracode.md, docs/sdk-plan-editing.md, docs/rewind-fork-rename.md, docs/request-correlation.md, docs/goal-notifications.md, docs/design/skill-trigger-unification.md, docs/design/codex-goals-app-server.md, docs/background-work-status.md, .claude/agents/e2e-verifier.md, .claude/skills/self-review/SKILL.md, .claude/skills/codex-guide/SKILL.md, .claude/skills/triage/SKILL.md, .claude/settings.json, tmp/verification/issue54-xhigh-investigation-2026-04-20.md, docs/user-message-filter-comparison.md, docs/oss-message-handling-research.md, docs/codex-sdk-investigation.md, docs/claude-cli-protocol.md, docs/design/maintainability-refactoring.md, packages/bridge/src/background-completion-gate.ts, packages/bridge/src/codex-recovery.ts, packages/bridge/src/sdk-process.ts]
deepened: 2026-11-16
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

### 8. technique: A successful "done" push is held while background agents (not shells or monitors) are still live, because their reports start follow-up turns; it is released only after the session stays idle without agents for 2 s.
file: `packages/bridge/src/background-completion-gate.ts`
> Claude ends a turn with a result even when background agents are still
>  * live, and starts a follow-up turn on its own when they report back.
>  * Notifying on each of those results repeats the push for one piece of work.
>  * Shells and monitors do not hold the push: they may run indefinitely.
file: `packages/bridge/src/websocket.ts`
> const BACKGROUND_COMPLETION_SETTLE_MS = 2_000;
file: `docs/background-work-status.md`
> Once the session stays idle without agents for 2 s, it pushes the latest held result. A later
>   result with no agents replaces the held one and is pushed directly. Error
>   results are pushed immediately. Stopped results discard the held one.

### 9. finding: With one background subagent running `sleep 25` in a background shell, Claude Code emitted results at 5.6 s and 16.5 s and reported idle at 16.5 s while the shell was live; the real completion came at 37.7 s, so turn end and idle state are not task completion.
file: `docs/background-work-status.md`
> Observed with Agent SDK 0.3.316 (`CLAUDE_CODE_EMIT_SESSION_STATE_EVENTS=1`, one
> background subagent that runs `sleep 25` in a background shell):
file: `docs/background-work-status.md`
> 5.6  result "launched"
> 12.8 subagent ends, its shell keeps running → follow-up turn
> 16.5 result "…still waiting"
> 16.5 session_state_changed idle      (shell still live)
file: `docs/background-work-status.md`
> 37.7 result "bg complete"
file: `docs/background-work-status.md`
> - `session_state_changed: idle` is not enough: it fires while a subagent's
>   shell is still running, and the subagent resumes later.
> - The task set can empty for a moment before a task resumes or a follow-up
>   turn starts.
limits: one observed run with Agent SDK 0.3.316; no repeated trials stated.

### 10. technique: Opt-in usage-limit auto-recovery retries only explicit usage-limit (HTTP 429) failures that upstream will not retry itself, waits max(reset time, 10 s × 2^attempts capped at 300 s), allows 5 sends per manual-input cycle, and fails closed when goal or approval state is unknown.
file: `docs/design/codex-usage-limit-recovery.md`
> - Cover explicit usage-limit / HTTP 429 failures only. Authentication errors,
file: `packages/bridge/src/codex-recovery.ts`
>   return matched && !upstreamRetry ? { reason: (messages[0] ?? "Codex usage limit").slice(0, 600), retryAt } : null;
file: `packages/bridge/src/codex-recovery.ts`
>     const fallback = Date.now() + Math.min(300_000, 10_000 * 2 ** this.value.attempts);
>     const retryAt = Math.max(fallback, failure.retryAt ?? 0);
file: `packages/bridge/src/codex-recovery.ts`
>     try { allowed = await this.hooks.canResume(); } catch { /* Unknown goal/transport state must not execute work. */ }
file: `docs/design/codex-usage-limit-recovery.md`
> - Allow at most five automatic submissions per manual-input cycle. Meaningful
>   progress does not replenish this total budget or reset the backoff.
file: `docs/design/codex-usage-limit-recovery.md`
> A confirmed pre-start rejection may retry the original typed input, preserving
> images, skills, and mentions without deleting temporary assets prematurely.
> An in-progress failure uses a visible continuation message, not a replay of the
> original task. A continuation instruction is not an exactly-once guarantee;
> the agent can still repeat completed operations and consume additional usage.

### 11. technique: Input sent while the agent works is either steered into the running turn at the next safe point (Claude `priority: "next"`, no interrupt) or held in a one-slot queue sent after the turn; a failed steer falls back to the queue instead of being dropped.
file: `packages/bridge/src/sdk-process.ts`
>     const message: SDKUserMsg = {
>       ...this.buildUserMessage(text, images),
>       priority: "next",
>     };
file: `docs/design/input-delivery.md`
> - If steering fails (for example the Codex turn ended first), the message is held
>   in the slot instead of being dropped.
file: `docs/design/input-delivery.md`
> - Known limitation: Claude Code stores steered (mid-turn) messages differently
>   in its transcript, so they do not appear in resumed history yet.

### 12. instance: A long-running goal is thread-level state stored apart from the conversation, but it still has to be fed into each turn's model input, so it is not memory that costs no context; a goal's "complete" reflects the agent's own record, not independent verification (unmeasured).
file: `docs/design/codex-goals-app-server.md`
> ただし、モデルが各 turn で goal を考慮するには goal 情報をモデル入力へ反映する必要がある。
> つまり「コンテキストを消費しない無限の記憶」ではない。
file: `docs/goal-notifications.md`
> - 達成状態はCodexの記録を表す。成果の正しさをBridgeが独立検証するものではない。

### 13. finding: In one 3516-line Claude Code session log, only 22 of 477 `user` entries carried text, and 5 of those 22 were compaction summaries and 3 were skill-load prompts; `isSynthetic` is never written to the JSONL.
file: `docs/user-message-filter-comparison.md`
> セッション: 9d8edf3b (3516行, 477 userエントリ)
> テキスト付きユーザーメッセージ: 22 件 (tool_resultのみは除外済み)
file: `docs/user-message-filter-comparison.md`
> |  5件 | 5 | None | True | True | This session is being continued from a previous co... |
> |  3件 | 3 | True | None | None | Base directory for this skill: /Users/k9i-mini/Wor... |
file: `docs/user-message-filter-comparison.md`
> | `isSynthetic` | - | 0件 | **JSONLには一切保存されない**（ランタイム専用） |
limits: one session for the per-message counts; flag counts are across the author's projects; no Claude Code version stated.

### 14. finding: Through the Codex SDK (0.101.0), `approvalPolicy: "on-request"` behaved the same as `"never"`, so there was no runtime approval and the sandbox mode was the main safety mechanism.
file: `docs/codex-sdk-investigation.md`
> > SDK バージョン: `@openai/codex-sdk@0.101.0`
file: `docs/codex-sdk-investigation.md`
> approvalPolicy: "on-request"  → SDK経由では "never" と同じ動作 ★実測結果
file: `docs/codex-sdk-investigation.md`
> - `sandboxMode` がCodexの安全性を担保する主要な仕組み
limits: one SDK/CLI version (0.101.0, investigated 2025-02-13); number of trials not stated.

### 15. finding: A direct app-server probe asking for `effort: "xhigh"` on gpt-5.4 got `reasoningEffort: "high"` back; after removing the global effort setting, both `high` and `xhigh` returned `null`, so the requested effort can be silently changed by external config.
file: `tmp/verification/issue54-xhigh-investigation-2026-04-20.md`
> - Before removing the global effort setting:
>   - `thread/start` with `effort: "xhigh"` returned `reasoningEffort: "high"`
> - After removing the global effort setting:
>   - `thread/start` with `effort: "high"` returned `reasoningEffort: null`
>   - `thread/start` with `effort: "xhigh"` also returned `reasoningEffort: null`
file: `tmp/verification/issue54-xhigh-investigation-2026-04-20.md`
> - `model: "gpt-5.4"`
file: `tmp/verification/issue54-xhigh-investigation-2026-04-20.md`
> 2. If the app should display the requested value, preserve both:
>    - requested effort
>    - resolved/runtime effort
limits: one probe per setting, model gpt-5.4, 2026-04-20; cause (provider bug or config) left undecided.

### 16. instance: The review skill chooses self-review or an independent reviewer subagent by impact (auth, protocol, state, distribution boundaries), not line count, and briefs the subagent with the original request, diff and checks done without leading its verdict (unmeasured).
file: `.claude/skills/self-review/SKILL.md`
> 文言修正や既存パターンに沿う低リスク変更は自己レビューでよい。認証・プロトコル・状態管理・配布境界など、見落としの影響が大きい変更は独立レビューを使う。行数だけで判断しない。
file: `.claude/skills/self-review/SKILL.md`
> - サブエージェントには元の依頼、対象差分と必要なファイル、実施済み検証を渡す。期待する判定を誘導しない。

### 17. instance: A guide skill forbids answering about the agent's own permission rules from memory: check official docs, then run `codex execpolicy check` on at least one command to allow and one to block, and report doc facts and locally verified facts separately (unmeasured).
file: `.claude/skills/codex-guide/SKILL.md`
> - **記憶で断定しない。** まず OpenAI の公式 Codex docs を確認する。
file: `.claude/skills/codex-guide/SKILL.md`
> 最低 2 パターン確認すること。
> 
> - 許可したいコマンド
> - 止めたい、または prompt にしたいコマンド
file: `.claude/skills/codex-guide/SKILL.md`
> - 公式 docs を見てわかったことと、ローカルで検証したことを分けて書く。

### 18. instance: Session rename is done by appending a `custom-title` entry to the session JSONL rather than sending a slash command, because routing a deterministic operation through the LLM is unreliable (unmeasured).
file: `docs/rewind-fork-rename.md`
> **Approach B — スラッシュコマンド経由（非推奨）:**
> - `/custom-title <name>` を CLI プロセスに送信
> - LLMを経由するため不安定
