---
repo: cyrusagents__cyrus
url: https://github.com/cyrusagents/cyrus
commit: 3bcc5c99816e65d36682e23ea771800dae4fc84e
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, CLAUDE.md, AGENTS.md, CHANGELOG.md, skills/verify-and-ship/SKILL.md, skills/implementation/SKILL.md, skills/investigate/SKILL.md, packages/edge-worker/prompts/orchestrator.md, packages/edge-worker/src/prompts/failureModePromptAddendum.ts, packages/edge-worker/src/RunnerConfigBuilder.ts, packages/claude-runner/src/home-directory-restrictions.ts, packages/claude-runner/src/session-env.ts, packages/claude-runner/src/sandbox-requirements.ts, apps/f1/test-drives/004-validation-loop-planted-bug.md, packages/edge-worker/prompts/debugger.md, packages/edge-worker/prompts/scoper.md, packages/edge-worker/prompts/builder.md, packages/edge-worker/prompts/graphite-orchestrator.md, packages/edge-worker/prompts/todolist-system-prompt-extension.md, packages/gemini-runner/src/prompts/system.md, skills/debug/SKILL.md, skills/summarize/SKILL.md, skills/f1-test-drive/SKILL.md, spec/f1/ARCHITECTURE.md, packages/CLAUDE.md, CHANGELOG.internal.md, docs/SETUP_SCRIPTS.md, apps/f1/test-drives/2026-01-13-multi-repo-orchestration.md, apps/f1/test-drives/2026-03-10-orchestrator-child-result-writing-fix.md, apps/f1/test-drives/2026-04-13-cypack-1066-egress-proxy-comprehensive-validation.md, apps/f1/test-drives/2026-04-13-cypack-1066-egress-proxy-header-injection-validation.md, apps/f1/test-drives/2026-05-11-cypack-1190-auto-memory-directory.md, apps/f1/test-drives/2026-05-15-cypack-1204-stop-hook-fix.md, apps/f1/test-drives/2026-05-28-cypack-1261-repo-local-skills.md, apps/f1/test-drives/2026-06-11-cypack-1310-schedulewakeup.md, packages/edge-worker/src/EgressProxy.ts, packages/edge-worker/src/EdgeWorker.ts, packages/edge-worker/src/PromptBuilder.ts, packages/edge-worker/src/SlackChatAdapter.ts, packages/claude-runner/src/ClaudeRunner.ts, packages/core/src/issue-tracker/types.ts]
---
A self-hosted service that takes issues from trackers and chat (Linear, GitHub, GitLab, Slack), runs a coding-agent CLI (Claude Code, Codex, Cursor, Gemini, OpenCode) on each in its own git worktree, and streams the agent's activity back to the tracker.

## Items

### 1. technique: A Stop hook blocks the agent's first attempt to end the session while the worktree has uncommitted tracked changes or unpushed commits, tells it to commit, push and open a PR, and lets the second stop through
file: `packages/edge-worker/src/RunnerConfigBuilder.ts`
> // Prevent infinite loops: if the hook already fired, allow the stop.
> 						if (stopInput.stop_hook_active) {
> 							return {};
> 						}
file: `packages/edge-worker/src/RunnerConfigBuilder.ts`
> "If the work is genuinely complete and a PR is not appropriate (for example, a question or research task with no intended code changes), you may stop again — this guardrail only blocks once per session."
file: `packages/edge-worker/src/RunnerConfigBuilder.ts`
> * Uses `--untracked-files=no` so that pre-existing untracked files in the
>  * customer's worktree (scratch files, local env files, IDE artifacts) do not
>  * wedge the session. Files Cyrus creates via Write/Edit are marked with
>  * `git add --intent-to-add` by `IntentToAddHook` so they still show as a
>  * tracked diff and block the stop when left uncommitted.

### 2. technique: Because tool-permission globs cannot express "deny home except these paths", the runner walks the home directory and emits an explicit Read deny for every sibling not on the path to the worktree or other allowed directories
file: `packages/claude-runner/src/home-directory-restrictions.ts`
> * For each ancestor directory, we enumerate its children and deny Read access
>  * to any that are not ancestors of, or equal to, one of the allowed paths.
file: `CLAUDE.md`
> - `Read(~/**)` does **not work** as a `disallowedTools` pattern — `~` is not expanded to the home directory path by Claude Code, so the pattern never matches.
file: `CLAUDE.md`
> **Key invariant**: If sandbox is enabled, both systems should restrict home directory reads. If sandbox is disabled (e.g. in local dev), only tool permissions apply — and those require explicit enumeration via `buildHomeDirectoryDisallowedTools`.

### 3. technique: Every customer-facing system prompt gets an addendum telling the agent to self-report failures through an MCP tool, with concrete triggers (user dissatisfaction, a repeated correction, 3+ attempts without progress) and verbatim user and agent snippets
file: `packages/edge-worker/src/prompts/failureModePromptAddendum.ts`
> 3. You recognize you have made 3+ attempts at the same unresolved problem within this session without making forward progress (e.g. the same test keeps failing for the same reason; the same screenshot keeps not getting returned; you keep editing the wrong file).
file: `packages/edge-worker/src/prompts/failureModePromptAddendum.ts`
> It reminds the model to quote the
>  * user verbatim and paste its own failing output rather than a paraphrase.
>  * Without that, failure tickets degrade into editorial summaries that the
>  * on-call team can't act on.
file: `packages/edge-worker/src/prompts/failureModePromptAddendum.ts`
> - Continue trying to fix the underlying problem after you log the failure mode. Logging is a signal to the Cyrus team; it is not a substitute for resolving the user's request.

### 4. technique: The orchestrator prompt splits a parent issue into sub-issues whose descriptions require the child agent to return exact verification commands and expected outcomes, which the parent then runs in the child's worktree before merging
file: `packages/edge-worker/prompts/orchestrator.md`
> Upon completion of this sub-issue, the assigned agent MUST provide detailed verification instructions in their final response to allow the parent orchestrator to validate the work. The agent must include:
file: `packages/edge-worker/prompts/orchestrator.md`
> 1. **Navigate to Child Worktree**: `cd /path/to/child-worktree` (get path from agent session)
> 2. **Execute Verification Commands**: Run all commands provided by the child agent
> 3. **Validate Expected Outcomes**: Compare actual results against child's documented expectations

### 5. finding: In one test drive with a planted bug, the verify-fix loop (max 4 iterations) failed on iteration 1 with 3 failing tests, ran the fixer, and passed on iteration 2 with 17 tests passing
file: `apps/f1/test-drives/004-validation-loop-planted-bug.md`
> | 1/4 | ❌ FAIL | 3 tests failing in `reverse()` method | Run fixer |
> | 2/4 | ✅ PASS | 17 tests passing, TypeScript OK | Advance to git-gh |
file: `CHANGELOG.md`
> - **Validation loop with retry logic** - When verifications fail during the full-development procedure, Cyrus now automatically runs a fixer subroutine to address issues, then re-runs verification up to 4 times.
limits: a single run on a toy repository (2025-12-17); the issue told the agent not to run tests during coding so the bug would survive. The procedure-based validation loop was later replaced by skills (CHANGELOG "Skills replace rigid procedure workflows") and no validation-loop code remains in packages/*/src, so treat as superseded.

### 6. idea: To exercise an agent's failure-recovery path, plant a plausible pre-existing bug the agent will not notice while coding but the verification step will catch, because a capable agent otherwise passes on the first try
file: `apps/f1/test-drives/004-validation-loop-planted-bug.md`
> When testing the validation loop, the agent is "too good" - it typically writes correct code on the first try, so the validation always passes on iteration 1. We needed a reliable way to trigger the failure → fixer → retry path.
file: `apps/f1/test-drives/004-validation-loop-planted-bug.md`
> 1. **Won't be noticed** during the coding phase (agent focuses on new feature)
> 2. **Will be caught** during the verification phase (tests fail)
> 3. **Can be fixed** by the fixer subroutine (straightforward bug)

### 7. instance: A fixed classifier-routed procedure/subroutine pipeline was replaced by skills the agent discovers at runtime, with a Stop hook keeping the one hard requirement (ship a PR) (unmeasured)
file: `CHANGELOG.md`
> - **Skills replace rigid procedure workflows** - Agent sessions now use flexible, customizable skills instead of fixed procedure sequences. Skills are discoverable at runtime, giving the agent more natural control over its workflow. A Stop hook ensures PRs and summaries are always created before sessions end.
file: `CHANGELOG.md`
> Uses fast "haiku" model for 10-second classification.

### 8. instance: When adding a new agent CLI harness, tool start and completion events must be mapped into the shared message shape as an acceptance criterion, after Codex tool events went unmapped and edits were invisible (unmeasured)
file: `CLAUDE.md`
> Codex emitted tool activity at `item.started`/`item.completed` events, but those were initially not mapped to `tool_use`/`tool_result`. The result was missing action/file-edit visibility in Linear. For any new harness, treat tool lifecycle mapping as a first-class acceptance criterion, not a formatter-only concern.
file: `CLAUDE.md`
> For Cursor-like providers, do not rely on dynamic SDK tool constraints alone—add a translation layer (for example `mcp__server__tool` -> `Mcp(server:tool)`, `Bash(...)` -> `Shell(...)`) and sync project permissions before each run and between subroutines.

### 9. instance: Prompt-assembly tests must assert the entire assembled system and user prompt, not substrings, so any change in prompt structure is caught (unmeasured)
file: `CLAUDE.md`
> **CRITICAL: Always assert the ENTIRE prompt, never use partial checks like `.toContain()`**
file: `CLAUDE.md`
> This ensures comprehensive test coverage and catches regressions in prompt structure, formatting, and content. Partial assertions with `.toContain()` are too weak and can miss important changes.

### 10. instance: Strip credentials from the environment of agent-spawned subprocesses; the changelog claims this is done, but the current code overlays the full parent environment and leaves the scrub flag off (unmeasured)
file: `CHANGELOG.md`
> - **Agent subprocess credential scrubbing** — Agent sessions set `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1` so the SDK automatically strips authentication credentials (API keys, OAuth tokens) from Bash subprocess environments.
file: `packages/claude-runner/src/session-env.ts`
> * Note: CLAUDE_CODE_SUBPROCESS_ENV_SCRUB is intentionally not included
>  * while the Linux bubblewrap sandbox side effects it triggers are being
>  * investigated. See CYPACK-1108.
file: `packages/claude-runner/src/session-env.ts`
> * Overlays the full parent `process.env` so HOME (and other inherited vars) are
>  * available to tools that depend on them

### 11. technique: A session for an issue with unresolved blocked-by relations is parked without creating a worktree or runner, the tracker is told it will start when the blockers resolve, and a state-change webhook on the last blocker replays its start; a stacked issue takes its blocker's branch as base.
file: `packages/edge-worker/src/EdgeWorker.ts`
> 		if (blockResult.blocked) {
> 			// Park the session — don't create worktree or runner
file: `packages/edge-worker/src/EdgeWorker.ts`
> 	 * Sessions parked due to blocked-by dependencies.
> 	 * Key: Linear issue ID (the blocked issue)
> 	 * Value: All data needed to replay initializeAgentRunner when unblocked
file: `packages/edge-worker/src/EdgeWorker.ts`
> 	 * When a blocking issue is completed, wake up any parked sessions that were waiting on it.
file: `packages/edge-worker/prompts/graphite-orchestrator.md`
> The `graphite` label combined with a "Blocked By" relationship tells the system to:
> - Create the new branch based on the blocking issue's branch (not main)

### 12. finding: With the default cold mode, an agent-scheduled wakeup never fired: the runner closed the agent's input on the turn's `result`, and the CLI process was gone 49s before the wakeup was due; a field-level diff found zero differences between `result` messages with and without pending work.
file: `apps/f1/test-drives/2026-06-11-cypack-1310-schedulewakeup.md`
> | 18:23:11 | Verified: **F1 server has zero child processes** — CLI subprocess already exited, 49s before the scheduled wakeup |
> | 18:24:00 | Scheduled wakeup deadline — **nothing fired** |
file: `apps/f1/test-drives/2026-06-11-cypack-1310-schedulewakeup.md`
> Identical message shape: `result` → `session_state_changed: idle`, Stop hook
> fired with `session_crons: []`. A field-level diff of the full `result`
> messages from A and B (excluding volatile timing/usage fields) found **zero
> differences** — the `result` message carries no pending-work information.
file: `apps/f1/test-drives/2026-06-11-cypack-1310-schedulewakeup.md`
>    `session_state_changed: idle` docs call it the "authoritative turn-over
>    signal" — turn over, not session over.
limits: one cold and one warm F1 run plus a three-scenario SDK harness on `@anthropic-ai/claude-agent-sdk@0.3.173`; a backgrounded `&` process stays invisible to the fix by design.

### 13. technique: An internal Stop hook records the SDK's pending work (scheduled wakeups and crons, backgrounded tasks) on every stop, and on a success result the runner keeps the agent's input stream open while any remain, so the wakeup turn runs; error results always close.
file: `packages/claude-runner/src/ClaudeRunner.ts`
> 	 * The Stop hook is the only place the SDK reports work that will wake the
> 	 * session later (ScheduleWakeup/CronCreate timers, backgrounded tasks);
> 	 * the recorder runs on every stop attempt and overwrites the previous
> 	 * snapshot, so by the time the `result` message reaches the query loop
> 	 * the snapshot is current for that turn (the hook fires before `result`
> 	 * is emitted). The recorder never blocks the stop.
file: `packages/claude-runner/src/ClaudeRunner.ts`
> 					// When a scheduled wakeup or background task is still in
> 					// flight, completing the prompt would close the CLI's stdin
> 					// and kill the in-process timer with it (verified in the
> 					// CYPACK-1310 test drive) — hold the prompt open instead and
> 					// let the wakeup turn run; its own Stop hook reports empty
> 					// pending work, and the result that follows completes the
> 					// prompt here. Error results always complete: pending-work
> 					// state may be stale when a turn dies mid-flight.

### 14. technique: When the issue's title, description or attachments change while a session runs, the change is streamed into the running session as an `<issue_update>` block holding old and new values plus guidance to judge whether it affects the plan; idle sessions are not resumed.
file: `packages/edge-worker/src/PromptBuilder.ts`
> 		if ("description" in updatedFrom) {
> 			parts.push(`  <description_change>`);
> 			parts.push(
> 				`    <old_description>${updatedFrom.description ?? ""}</old_description>`,
> 			);
file: `packages/edge-worker/src/PromptBuilder.ts`
> 			`  The issue has been updated while you are working on it. Please evaluate whether these changes`,
file: `CHANGELOG.internal.md`
> - Reworked `handleIssueContentUpdate()` in `EdgeWorker.ts` to be streaming-only: issue update events are now ONLY delivered to currently running sessions via `addStreamMessage()`. Idle sessions are no longer resumed. If the runner doesn't support streaming input, the event is silently ignored. Added webhook deduplication using `createdAt:issueId` composite key with bounded `processedIssueUpdateKeys` set (auto-prunes at 500 entries). Added DEBUG-level logging that traces the webhook key and changed fields for each delivery. Replaced 5 tests with 7 tests in `EdgeWorker.issue-update-multiple-sessions.test.ts`. ([CYPACK-954](https://linear.app/ceedar/issue/CYPACK-954), [#977](https://github.com/ceedaragents/cyrus/pull/977))

### 15. technique: Chat thread history given to a new session keeps the agent's own earlier replies, labelled `assistant (you)`, instead of filtering them out, so a follow-up session (even on a different runner) sees the full conversation.
file: `packages/edge-worker/src/SlackChatAdapter.ts`
> 				const author = this.isSelfMessage(msg, selfBotId)
> 					? "assistant (you)"
> 					: (msg.user ?? "unknown");
file: `CHANGELOG.internal.md`
> - `SlackChatAdapter.fetchThreadContext()` no longer filters out the bot's own replies. Follow-up sessions (especially after a runner type change) now retain full conversation history, with the agent's own messages labeled as `"assistant (you)"`.

### 16. technique: Chat sessions get one auto-memory directory per platform, shared by every thread and added to the allowed directories, while each thread keeps its own isolated workspace; a per-thread memory was the first design and was reworked on user feedback.
file: `packages/edge-worker/src/RunnerConfigBuilder.ts`
> 		// Shared auto-memory across all chat threads on this platform. Lives
> 		// under cyrusHome (not the per-thread workspace) so memory built up in
> 		// one Slack thread is available to every other Slack thread.
file: `apps/f1/test-drives/2026-05-11-cypack-1190-auto-memory-directory.md`
> - The first cut namespaced the memory dir per-thread (`<workspacePath>/memory`). User feedback clarified that memory should be shared across all Slack threads, not isolated per thread. Reworked to `<cyrusHome>/<platformName>-memory`.

### 17. technique: An egress forward proxy for the agent sandbox filters subprocess traffic by domain and brokers credentials by injecting per-domain headers, terminating TLS with a per-instance CA only for domains that have header rules; it does not see the model's own API calls, MCP traffic or file tools.
file: `packages/edge-worker/src/EgressProxy.ts`
>  * Scope: The SDK's sandbox.network proxy only intercepts traffic from
>  * Bash tool subprocesses (git, gh, npm, curl, etc.). Claude's own inference
>  * API calls, MCP server traffic, and built-in file tools (Read/Edit/Write)
>  * are NOT routed through this proxy.
file: `packages/edge-worker/src/EgressProxy.ts`
>  * - Domain-based allow/deny filtering for subprocess traffic
>  * - TLS termination (MITM) for domains with header transform rules
>  * - Per-domain header injection (credentials brokering)
file: `packages/edge-worker/src/EgressProxy.ts`
>  * TLS termination is selective — only domains with transform rules get intercepted.

### 18. finding: A skills allowlist only filters skills the CLI already discovered; skills in a sub-worktree were found only when that directory was passed with --add-dir, both with the allowlist set to all and to the skill's name, and never without it.
file: `apps/f1/test-drives/2026-05-28-cypack-1261-repo-local-skills.md`
> The SDK `skills` flag is a **context filter over *discovered* skills**, not a discovery mechanism (SDK docs: *"a context filter, not a sandbox: unlisted skills are hidden… but their files remain on disk"*).
file: `apps/f1/test-drives/2026-05-28-cypack-1261-repo-local-skills.md`
> | No `additionalDirectories` | **false** — cwd scan does not recurse | false |
> | `additionalDirectories:[sub_added]`, `skills:'all'` | **true** — discovered | false |
> | `additionalDirectories:[sub_added]`, `skills:['canary-added-skill']` (Cyrus's shape) | **true** — discovered + enabled | false |
limits: one deterministic SDK probe plus a single-repo live session; the live model turn failed with `Not logged in`, and multi-repo wiring was checked only by unit test.

### 19. instance: Label-routed debugger and builder system prompts tell the agent to treat itself as an orchestrator of sub-agent Tasks: never read files directly for exploration and load only the files it is editing, for context efficiency (unmeasured)
file: `packages/edge-worker/prompts/debugger.md`
> <context_optimization_instructions>
> CRITICAL RULES for context efficiency:
> 1. **NEVER read files directly for exploration** - ALWAYS use Task
> 2. **NEVER load multiple files** - use Task to analyze across files
> 3. **ONLY load files you are actively editing** - everything else via Task
> 4. **Chain Tasks together** - break complex operations into multiple Tasks

### 20. technique: An in-memory issue-tracker double with an RPC server and CLI lets an agent drive the whole agent product end to end (create issue, start session, read rendered activities) with no external services; a skill decides from the diff whether a drive is needed and forbids placeholder reports.
file: `spec/f1/ARCHITECTURE.md`
> The F1 testing framework provides an end-to-end observable testing platform for the Cyrus agent system. It enables automated "test drives" of the product by implementing a CLI-based issue tracker that simulates Linear's functionality without requiring external dependencies.
file: `skills/f1-test-drive/SKILL.md`
> This is the canonical F1 applicability policy. Inspect the actual diff against the
> PR base and identify the behavior that needs validation before starting F1,
> selecting a fixture, or creating a report. Task size, issue labels, filenames,
> and a generic request to verify/ship are not sufficient reasons to run F1.
file: `skills/f1-test-drive/SKILL.md`
> is applicable but blocked, report the missing coverage and blocker honestly;
> do not relabel it as not applicable or substitute an unrelated passing drive.

### 21. instance: The Codex app-server backend adds a 60s per-request control-plane timeout, a 5-minute idle watchdog that fails a silent turn, and falls back to a fresh resume turn when a mid-turn comment is rejected, instead of dropping it (unmeasured)
file: `CHANGELOG.internal.md`
> - App-server backend robustness hardening: per-request control-plane timeouts in the JSON-RPC client (default 60s - a wedged app-server now rejects pending requests instead of hanging the session); a turn idle-watchdog that fails an in-flight turn after prolonged silence (default 5min, configurable/disable-able); and resilient mid-turn comment dispatch in EdgeWorker - if a steer-only backend rejects a message (turn ended in the race window), the comment now falls back to a fresh resume turn instead of being dropped (no-op for Claude, which never throws there). `thread/resume` across a fresh app-server process was validated end-to-end (context recalled after the process was killed). Concurrency/soak validated against the real binary: N simultaneous runners stay isolated (no cross-talk, distinct threads) and every app-server child process is reaped on both normal completion and abrupt mid-turn `stop()` (zero leaked processes). ([CYPACK-1288](https://linear.app/ceedar/issue/CYPACK-1288), [#1293](https://github.com/cyrusagents/cyrus/pull/1293))

### 22. instance: Dropped a procedure-based agent session architecture (procedure analyzer, subroutine sequencing, validation loop) for SKILL.md skills plus a Stop hook; the only stated reason is that procedures were "rigid" (unmeasured) (the case to avoid)
file: `CHANGELOG.internal.md`
> - Replaced rigid procedure-based agent session architecture with skills-based approach. Procedures (ProcedureAnalyzer, subroutine sequencing, validation loop) removed in favor of SKILL.md files delivered via Claude Agent SDK plugin (`cyrus-skills-plugin`).
file: `CHANGELOG.internal.md`
> Added Stop hook to `RunnerConfigBuilder` with `stop_hook_active` guard to ensure PRs/summaries are created before session ends.

### 23. finding: Dropped registering browser-extension MCP tools in every agent session; in cloud sessions they could never connect, always failed, and agents looped on a misdiagnosis instead of falling back. The flag and its guidance hooks were removed (the case to avoid)
file: `CHANGELOG.md`
> - **Claude-in-Chrome browser integration is no longer enabled for agent sessions.** Cyrus previously passed `--chrome` to every Claude runner session, which registered the `mcp__claude-in-chrome__*` MCP tools. In cloud-runtime sessions there is no path from the worker to the user's local Chrome extension, so those tools always failed with "Browser extension is not connected" — leading agents to loop on a misdiagnosis instead of falling back. The flag and the associated screenshot/GIF upload-guidance hooks have been removed.
limits: none stated (cloud-runtime sessions only; one reported issue, PRO-9)
