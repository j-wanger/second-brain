---
repo: vercel-labs__durable-harness
url: https://github.com/vercel-labs/durable-harness
commit: 135dee512c6a7aebe710617426c4947c9d2ad498
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/benchmarking.md, docs/followups.md, docs/queue-send-and-hold.md, docs/package-size.md, packages/harness-world/src/types.ts, packages/harness-world/src/errors.ts, packages/harness-world/src/driver.ts, packages/harness-world/src/pipelined-log.ts, packages/harness-process/src/tools.ts, packages/harness-process/src/recovery.ts, packages/harness-opencode/src/sandbox.ts, packages/bench/src/stats.ts]
---
A library that runs coding-agent harnesses (Pi, OpenCode, fx, Claude Code, Codex) as durable workflow runs: every model and tool call is an intent/outcome pair in an event log, so a crashed turn resumes from the log on another machine without re-running unsafe side effects.

## Items

### 1. technique: Every tool carries a replay policy; after a crash a `safe` call (read, model call) reruns, a `never` call (write, shell, payment) returns an "interrupted" result with partial output instead of running twice.
file: `packages/harness-world/src/types.ts`
> * What to do with an effect whose intent is committed (`step_started`) but
>  * whose outcome is not, because the process running it died.
>  *
>  * - `safe`: run it again. Reads, idempotent writes, model calls.
>  * - `never`: do not rerun. The harness gets an *interrupted* result carrying
>  *   whatever partial output reached the log, and decides what to do.
file: `packages/harness-opencode/src/sandbox.ts`
>  *   (write, edit, patch, shell) are `replay: 'never'`: one cut off is
>  *   reported as "may or may not have taken effect", never run again by
>  *   itself. Each write reaches the Drive (`FSYNC`) before its outcome is
>  *   recorded. Read, glob and grep are `safe`.

### 2. technique: On resume, a "recovery note" built from the log is injected as a user message listing each in-flight tool call's status (completed, failed, interrupted-unsafe, retryable) and telling the model to check state before repeating.
file: `packages/harness-process/src/recovery.ts`
>     '[Recovery] Your previous turn was interrupted: the process running it stopped, and this session was resumed from its durable log.',
file: `packages/harness-process/src/recovery.ts`
>       return [`${head} interrupted before it reported a result. It is not safe to repeat, and it may have taken effect: check before repeating it.`];
>     case 'retryable':
>       return [`${head} interrupted before it reported a result. It is safe to repeat.`];
file: `packages/harness-process/src/recovery.ts`
>   lines.push('', 'Check the actual state before repeating anything that may have taken effect, then carry on with the task.');

### 3. technique: With harness built-in tools disabled, all tools go through a bridge keyed by the harness's tool-call id, so a resumed harness re-issuing a finished call gets the recorded result and every side effect has a logged intent first.
file: `packages/harness-process/src/tools.ts`
>  * replay policy: a call the log already finished returns its recorded
>  * result without running (a resumed harness that re-issues a call gets the
>  * same answer), a `replay: 'never'` call interrupted by a crash comes back
>  * as an interrupted result, never a second run. With the harness's built-in
>  * tools turned off, these are its only tools, so every side effect it can
>  * cause has an intent in the log before it runs.

### 4. technique: Run-ahead durability: log writes are pipelined and acknowledgements awaited only at barriers, before an effect that must not run twice; a drive whose oldest unacked write exceeds 5000 ms demotes itself, unless a `never` effect is running.
file: `packages/harness-world/src/driver.ts`
>    * Run-ahead durability (pipelined-log.ts): drives write through
>    * a `PipelinedLog` and wait for acks only at barriers (before an effect
>    * that must not run twice, before giving up the session).
file: `packages/harness-world/src/driver.ts`
>  * Never while a `replay: 'never'` effect of it is in `fn`
>  * (`PipelinedLog.liveHeld`): a recovery would mark it interrupted while it
>  * runs.
>  */
> export const RUN_AHEAD_DEMOTE_MS = 5000;

### 5. technique: The tool description and system prompt tell the model where commands run and that a cut-off call may have partly run, so the model's prior matches the recovery semantics.
file: `packages/harness-opencode/src/sandbox.ts`
> export const SANDBOX_SHELL_NOTE = "It runs in this session's own sandbox, a Linux VM; a command that was cut off (the session moved, or ran out of time) may have partly run.";

### 6. instance: Model-chosen commands never run on the machine driving the session; agents are tool-less by default and Claude Code/Codex run only in a per-session sandbox. (unmeasured)
file: `README.md`
> Model-chosen commands and files run on a virtual workspace (`virtual()`) or
> in the session's own Vercel Sandbox (`sandbox()`), never on the machine that
> drives the session.

### 7. technique: Durability overhead is benchmarked as the median of per-round differences against a native baseline, with a 90% bootstrap interval (1000 resamples), at least 10 rounds, warm-up excluded, and rounds touched by crashes or cold starts dropped.
file: `packages/bench/src/stats.ts`
> /** The median of `xs` with a 90% bootstrap interval (1000 resamples). */
file: `docs/benchmarking.md`
> Run enough rounds for the interval to mean something: 10 at the least, 20
> for a p90. Keep a warm-up of a round or two (left out of the results), and
> start fresh sessions every few rounds so a long session's history does not
> grow into the numbers.

### 8. instance: A turn driven without a held queue message is bounded by a fixed 60 s deadline; effects cut at the deadline follow replay policy, so long `never` commands are interrupted, a stated cost of avoiding heartbeats. (unmeasured)
file: `docs/queue-send-and-hold.md`
> 2. It drives the turn in its own invocation, so the first words stream at
>    once, under a `deadline` anchor (`directDriveMs`, default 60 s, capped by
>    the invocation's own limit).
file: `docs/queue-send-and-hold.md`
> No effect starts in the deadline's last 15 s (`deadlineMarginMs`). An effect
> still running at the deadline is cut, and the continuation decides what to do
> with it from its replay policy:
file: `docs/queue-send-and-hold.md`
> So a long command early in a turn is cut: an `npm install` or a build that
> starts 30 s in, or a Sandbox's first attach that builds the image.
