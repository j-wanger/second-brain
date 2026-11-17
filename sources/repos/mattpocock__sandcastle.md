---
repo: mattpocock__sandcastle
url: https://github.com/mattpocock/sandcastle
commit: 8c2c5689a836a626232ff09b4c62cfdf72ad7684
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, AGENTS.md, docs/guide/core-concepts.md, docs/guide/iterations.md, docs/adr/0001-per-step-timeouts.md, docs/adr/0005-usage-raw-tokens-no-percentage.md, docs/adr/0010-structured-output.md, docs/adr/0011-resume-is-one-iteration.md, docs/adr/0018-fork-is-session-only.md, docs/adr/0019-completion-timeout-for-hanging-process.md, docs/adr/0020-prompt-expansion-fails-fast.md, docs/adr/0023-context-window-is-the-last-model-call.md, docs/research/permissions-systemic-fix.md, .out-of-scope/provider-error-retry.md, src/templates/parallel-planner/plan-prompt.md, src/ContextWindow.ts, src/Orchestrator.ts, src/extractStructuredOutput.ts, src/protectGitMounts.ts, src/syncOutRefusal.ts]
---
A TypeScript library that runs CLI coding agents (Claude Code, Codex, opencode and others) in isolated sandboxes (OS process sandboxes, containers, cloud VMs) on git branches or worktrees, with iteration loops, session resume/fork and structured output.

## Items

### 1. technique: Context-window usage is the input side of the last model call (cache reads and writes included), never a turn or session total; agents' reported totals overstated it (175k shown when the last request was ~32k).
file: `src/ContextWindow.ts`
>  * How full an iteration's context window was: the input side of its LAST
>  * model call, cache reads and cache writes included (see ADR 0023).
file: `docs/adr/0023-context-window-is-the-last-model-call.md`
> - codex used `turn.completed.usage`, which sums every request of the session: `175k` shown when the last request was ~32k.

### 2. technique: Hung-agent handling: once the completion signal appears in output, the 600 s idle timeout is replaced by a 60 s grace window that resets on each line; expiry completes successfully with a warning instead of failing and discarding commits.
file: `src/Orchestrator.ts`
> const DEFAULT_IDLE_TIMEOUT_SECONDS = 10 * 60; // 600 seconds
> const DEFAULT_COMPLETION_TIMEOUT_SECONDS = 60;
file: `docs/guide/iterations.md`
> Instead, once the completion signal is observed in the output buffer, Sandcastle swaps in a short **[completion timeout](./glossary.md#completion-timeout)** (default 60 s). When it expires, the run resolves successfully with a warning that the process was hanging; `result.commits` and `result.completionSignal` are populated as if the process had exited cleanly. The timer resets on every subsequent output line, so trailing data emitted after the signal — token-usage events, terminal `result` events, a structured-output `<tag>` — is still captured.

### 3. idea: Retry is safe for idempotent infrastructure but not for assembling prompt content; a degraded or partial prompt wastes an agent run, so prompt assembly should fail fast and hand typed diagnostics to the orchestration layer.
file: `docs/adr/0020-prompt-expansion-fails-fast.md`
> - **Prompt expansion produces content the agent acts on.** Its failures
file: `docs/adr/0020-prompt-expansion-fails-fast.md`
>   preserve: retry is safe for idempotent infrastructure, unsafe for prompt
>   content.

### 4. technique: Structured agent output is taken from the last occurrence of a caller-named XML tag (self-correction wins), fence-unwrapped, strictly JSON-parsed and schema-validated; failure throws with the session id so the caller can resume with feedback.
file: `src/extractStructuredOutput.ts`
>  * - Finds the **last** occurrence of `<tag>...</tag>` in stdout.
>  * - For `Output.object`: unwraps optional Markdown fences, JSON-parses,
>  *   and validates against the Standard Schema.
file: `docs/adr/0010-structured-output.md`
> The error now also carries `sessionId?` and `sessionFilePath?`, populated from the iteration that produced the bad output (structured-output runs are single-iteration, so `iterations.at(-1)`). Both are optional: `sessionId` is absent for non-Claude agents that don't emit one, and `sessionFilePath` is only set when the session was captured to the host. The fields are additive and backward compatible.

### 5. technique: When a sandboxed agent needs a writable host .git to commit, git config, hooks, info and the worktree pointer are re-mounted read-only so the agent cannot plant code that git on the host would run.
file: `src/protectGitMounts.ts`
>  * The sandbox needs the host repo's `.git` writable to commit (objects, refs,
>  * the worktree's admin dir). But `config`, `hooks` and `info` there, the
>  * worktree's `.git` pointer file and its `commondir` decide what git commands
>  * on the host read and run. Each one is mounted again, read-only, at every

### 6. instance: The agent runner does not retry provider errors; it shells out to agent CLIs it does not own, so retry belongs in the provider or harness layer (unmeasured).
file: `.out-of-scope/provider-error-retry.md`
> - Blindly retrying on any non-zero exit code would mask real errors (bad prompts, auth failures, config issues) and waste time/money.
file: `.out-of-scope/provider-error-retry.md`
> **Principle:** Error handling and retry logic belong in the provider/harness layer, not in Sandcastle. Sandcastle fails fast on provider errors.

### 7. instance: Forking an agent session to fan out from one primed context isolates only the conversation record; concurrent forks still need distinct git branches or they race (unmeasured).
file: `docs/adr/0018-fork-is-session-only.md`
> The motivating use case in #523/#563 is fan-out: prime one expensive context, then dispatch N independent follow-ups concurrently. The instinct is that `--fork-session` enables this. It only half does. `--fork-session` makes the _session JSONLs_ independent, which is exactly what's needed to stop concurrent turns from corrupting the shared parent record. But the git layer is untouched: `generateTempBranchName` is second-granularity with no randomness (so forks fired in one tick collide on branch names), and `merge-to-head` runs `git merge` into the host's current branch (so concurrent forks race the git index).

### 8. instance: A planner agent assigns deterministic branch names per issue so re-planning preserves accumulated progress, and always emits its tagged output even when empty so the loop exits cleanly (unmeasured).
file: `src/templates/parallel-planner/plan-prompt.md`
> For each unblocked issue, assign a branch name using the exact format `sandcastle/issue-{id}` (no slug or other suffix). This must be deterministic so that re-planning the same issue always produces the same branch name and accumulated progress is preserved.
file: `src/templates/parallel-planner/plan-prompt.md`
> Always emit the `<plan>` tags, even when there is nothing to do. If there are no issues to work on at all, output `<plan>{"issues": []}</plan>` so the run can exit cleanly.
