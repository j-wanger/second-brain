---
repo: Ark0N__Codeman
url: https://github.com/Ark0N/Codeman
commit: f62c1f7e2f0860b13bea547ce75e0f9598a7514b
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, docs/respawn-state-machine.md, docs/reliable-input-delivery.md, docs/orchestrator-loop-research.md, docs/orchestrator-loop-architecture.md, docs/agent-teams/experiment-log.md, skills/codeman/SKILL.md, src/ai-idle-checker.ts, src/config/ai-defaults.ts, src/prompt-cache-keepwarm.ts, src/session-auto-ops.ts, src/session-submit-verifier.ts, src/ralph-stall-detector.ts, src/ralph-status-parser.ts, src/respawn-health.ts, src/cli-agent.ts]
---
A self-hosted controller that runs coding-agent CLIs (Claude Code, Codex and others) in persistent tmux sessions, keeps them working unattended (idle re-prompting, compaction, limit resume) and lets one agent spawn, prompt and collect from worker agents over an HTTP API and skill.

## Items

### 1. technique: Idle detection asks a fresh model over the last 16000 terminal characters for IDLE/WORKING, biased to WORKING when unsure or unparseable; 90 s timeout, disabled after 3 consecutive errors
file: `src/ai-idle-checker.ts`
> CRITICAL RULE: When in doubt, ALWAYS answer WORKING. False positives (saying IDLE when Claude is working) cause session interruptions. It's safer to wait longer than to interrupt active work.
file: `src/ai-idle-checker.ts`
>  * - Check times out (90s): Kill session, 1-min cooldown
>  * - Can't parse IDLE/WORKING: Treat as WORKING, 1-min cooldown
>  * - 3 consecutive errors: Disable AI check, fall back to noOutputTimeoutMs
file: `src/config/ai-defaults.ts`
> export const AI_IDLE_CHECK_MAX_CONTEXT = 16000;

### 2. technique: Prompt-cache keep-warm: a one-line nudge 5 minutes before cache expiry, only when at least 20_000 tokens are at stake, for up to 2 hours after the last real prompt, and not for agent-spawned workers by default
file: `src/prompt-cache-keepwarm.ts`
> /** Nudge this long before `expires_at`. The nudge's own request is what refreshes the timer. */
> export const KEEP_WARM_LEAD_MS = 5 * 60_000;
file: `src/prompt-cache-keepwarm.ts`
> /** Below this many tokens at stake a cold rewrite is cheap and a turn is not worth it. */
> export const KEEP_WARM_MIN_TOKENS = 20_000;
file: `src/prompt-cache-keepwarm.ts`
> /** Default cap: hours after the last real prompt during which nudges are sent. */
> export const DEFAULT_KEEP_WARM_MAX_HOURS = 2;
file: `src/prompt-cache-keepwarm.ts`
> export function keepWarmOn(choice: boolean | undefined, appDefault: boolean, spawnedByAgent: boolean): boolean {
>   return choice ?? (appDefault && !spawnedByAgent);
> }

### 3. finding: On real sessions, nearly every idle gap over one hour let the prompt cache go cold, and the first turn back re-wrote the whole context at 2x; the payoff of keep-warm concentrates in 1 to 4 hour gaps
file: `src/prompt-cache-keepwarm.ts`
>  * Why it exists: Claude Code gives a subscription's main conversation a one-hour cache and
>  * lets it expire after an hour idle. Measured on real sessions, nearly every gap over an
>  * hour went cold and the first turn back re-wrote the whole context at 2x; a keep-alive turn
>  * costs a cache read plus a one-word reply, a small fraction of the miss it prevents, and the
>  * payoff is concentrated in gaps of one to four hours, which is why there is a cap after the
limits: none stated (no session count or cost totals given; specific to Claude Code subscription caching)

### 4. technique: After programmatically sending a prompt, read the pane on a schedule and re-press Enter while the last composer line still holds the first 24 characters of the prompt
file: `src/session-submit-verifier.ts`
>  * The rule: after a write that carried a carriage return, read the pane on a short
>  * schedule; while the LAST composer line (the CLI's own prompt glyph) still holds the
>  * head of what was sent, send Enter again.
file: `src/session-submit-verifier.ts`
> /** How many leading characters of the prompt have to match, whitespace removed. */
> const PROMPT_HEAD_CHARS = 24;

### 5. finding: Claude Code 2.1.277 ignored Enter for 30 to 50 seconds after its composer painted: an Enter at 28 s left the prompt stranded, one at 51 s submitted
file: `src/session-submit-verifier.ts`
>  * Claude Code 2.1.277 (auto-installed 2026-09-18) takes typed text the moment its
>  * composer paints but ignores Enter for the first 30 to 50 seconds after it, so the
file: `src/session-submit-verifier.ts`
>  * cron, Ralph) burns its whole timeout on a turn that never started. Measured through
>  * the input route on 2026-09-19: an Enter at 28 s stranded, one at 51 s submitted.
limits: one CLI version (2.1.277), measured on 2026-09-19; number of trials not stated

### 6. technique: Token-threshold context management: auto-compact at 110_000 tokens and auto-clear at 140_000, sent only when the agent is idle, never both at once
file: `src/session-auto-ops.ts`
>  * Monitors token counts and triggers /compact or /clear commands when
>  * configurable thresholds are reached. Waits for Claude to be idle
>  * before sending commands, with retry logic and mutual exclusion
>  * (compact and clear never run simultaneously).
file: `src/session-auto-ops.ts`
> const DEFAULT_AUTO_CLEAR_THRESHOLD = 140_000;
> 
> /** Default auto-compact threshold when invalid value provided */
> const DEFAULT_AUTO_COMPACT_THRESHOLD = 110_000;

### 7. technique: Usage-limit auto-resume parses the stated reset time, waits 2 minutes past it, sends a continue prompt, and lets a fresh limit message re-arm the timer
file: `src/session-auto-ops.ts`
>  * when enabled and Claude stops on a usage-limit message ("5-hour limit
>  * reached ∙ resets 8pm" and friends — see usage-limit-patterns.ts), a timer
>  * is armed for the parsed reset time plus a safety buffer, then Escape
>  * (dismisses the rate-limit options dialog if open) and a "continue" prompt
>  * are sent so work resumes automatically. If the session is still limited,
>  * the fresh limit message re-arms the scheduler — that retry loop is the
>  * safety net for clock skew and parse imprecision.
file: `src/session-auto-ops.ts`
> /** Safety buffer after the stated reset time before resuming (2 minutes) */
> const RESUME_BUFFER_MS = 2 * 60_000;

### 8. technique: Autonomous-loop circuit breaker on an agent-emitted status block: progress means files modified or tasks completed; 2 no-progress iterations warn, 3 open, 5 failing-test iterations or BLOCKED open
file: `src/ralph-status-parser.ts`
>     const hasProgress = block.filesModified > 0 || block.tasksCompletedThisLoop > 0;
file: `src/ralph-status-parser.ts`
>       if (this._circuitBreaker.consecutiveNoProgress >= 3) {
>         this._circuitBreaker.state = 'OPEN';
>         this._circuitBreaker.reason = `No progress for ${this._circuitBreaker.consecutiveNoProgress} iterations`;
>         this._circuitBreaker.reasonCode = 'no_progress_open';
>       } else if (this._circuitBreaker.consecutiveNoProgress >= 2) {
>         this._circuitBreaker.state = 'HALF_OPEN';
file: `src/ralph-status-parser.ts`
>       if (this._circuitBreaker.consecutiveTestsFailure >= 5 && this._circuitBreaker.state !== 'OPEN') {
file: `src/ralph-status-parser.ts`
>     if (status === 'BLOCKED' && this._circuitBreaker.state !== 'OPEN') {

### 9. technique: An orchestrating agent cannot delete itself: ids match by prefix in both directions, and a self id under 8 characters counts as "maybe me", so the guard fails closed
file: `src/cli-agent.ts`
> export function isSelfSession(selfId: string, id: string): boolean {
>   if (!id || selfId.length < 8) return true;
>   return id.startsWith(selfId) || selfId.startsWith(id);
> }
file: `skills/codeman/SKILL.md`
> # Fail-CLOSED session delete. The DELETE lives INSIDE the guard on purpose: the older
> # `is_self "$SID" || curl -X DELETE ...` shape failed OPEN, because an undefined
> # is_self exits 127 and the `||` branch then ran the delete completely unguarded.

### 10. technique: Agent-to-agent prompts must be single-line because a multi-line paste cannot be confirmed as submitted; longer instructions go in a file whose path is sent
file: `src/cli-agent.ts`
>     return 'refusing: input must be a single line (a multi-line paste cannot be confirmed as submitted) — join them yourself, or write a file into the workspace and send its path';

### 11. instance: Several agent sessions share one checkout, so agents check the branch right before committing and stage explicit paths, never git add -A (unmeasured)
file: `CLAUDE.md`
> **The working tree is shared with other agent sessions.** Several Codeman sessions run against THIS one checkout, so another session can `git checkout` a different branch, or leave half-finished untracked files, while you are mid-task.
file: `CLAUDE.md`
> - **Never `git add -A`/`git add .`** — stage explicit paths. A sweep will pick up another session's WIP.

### 12. instance: A long skill tells the agent to run the fast path and stop reading, with the rest loaded per section on demand (unmeasured)
file: `skills/codeman/SKILL.md`
> the whole fast path: spawn N workers, task them, collect answers. **If §1 covers your
> job, run it and stop there.** The sections after it are for jobs it does not cover, and
> reading them to be thorough is the main reason a ten-second run takes minutes.
