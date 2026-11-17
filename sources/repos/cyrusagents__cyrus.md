---
repo: cyrusagents__cyrus
url: https://github.com/cyrusagents/cyrus
commit: 3bcc5c99816e65d36682e23ea771800dae4fc84e
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, AGENTS.md, CHANGELOG.md, skills/verify-and-ship/SKILL.md, skills/implementation/SKILL.md, skills/investigate/SKILL.md, packages/edge-worker/prompts/orchestrator.md, packages/edge-worker/src/prompts/failureModePromptAddendum.ts, packages/edge-worker/src/RunnerConfigBuilder.ts, packages/claude-runner/src/home-directory-restrictions.ts, packages/claude-runner/src/session-env.ts, packages/claude-runner/src/sandbox-requirements.ts, apps/f1/test-drives/004-validation-loop-planted-bug.md]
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
