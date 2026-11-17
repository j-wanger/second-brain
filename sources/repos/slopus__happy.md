---
repo: slopus__happy
url: https://github.com/slopus/happy
commit: e68ac4001dc7b96bc4468c34fc179ef1e8cd79c8
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, AGENTS.md, docs/permission-resolution.md, docs/research/unsupervised-development-guidelines-and-skills.md, docs/research/agent-teams-claude-code.md, docs/plans/agent-testing-layers.md, docs/plans/sandbox-runtime.md, docs/experimental/agents.md, docs/session-protocol.md, packages/happy-cli/src/sandbox/config.ts, packages/happy-cli/src/claude/claudeLocal.ts, packages/happy-cli/src/claude/utils/permissionMode.ts, packages/happy-cli/src/claude/utils/permissionHandler.ts, packages/happy-cli/src/claude/utils/systemPrompt.ts, packages/happy-cli/src/claude/utils/generateHookSettings.ts, .agents/skills/maintain/SKILL.md, .agents/skills/maintain/checkpoint.md, .agents/skills/control-flow/SKILL.md, .agents/skills/sessions/SKILL.md, .agents/skills/sessions/scripts/extract-skeleton.py, .agents/agents/triage-issues-and-prs.md, packages/happy-cli/experiments/NOTES.md, packages/happy-cli/CLAUDE.md, packages/happy-cli/src/claude/__fixtures__/goal-status/README.md, packages/happy-server/deploy/integration-tests/POSTMORTEM.md, packages/dev-environments/lab-rat-todo-project/exercise-flow.md, packages/dev-environments/lab-rat-todo-project/agents.md, docs/experimental/agents-engineer.md, docs/experimental/agents-manager.md, docs/plans/agent-sdk-upgrade-plan-mode-fix.md, docs/plans/happy-agent.md, docs/plans/generic-acp-runner.md, docs/competition/AGENTS.md, docs/competition/comparison-matrix.md, docs/competition/claude/message-protocol.md, docs/competition/opencode/runtime-tracing.md]
---
A remote-control wrapper (CLI, daemon, relay server, mobile app) around Claude Code, Codex and other coding agents, so sessions can be watched, steered and approved from another device, with a provider-neutral session protocol and an optional OS-level sandbox.

## Items

### 1. technique: When the OS-level sandbox is on, agent permission prompts are forced off (Claude gets --dangerously-skip-permissions, every per-message mode becomes bypassPermissions); but sandbox init failure falls back to running unsandboxed
file: `packages/happy-cli/src/claude/utils/permissionMode.ts`
> /**
>  * Enforce sandbox permission policy for Claude.
>  * When sandbox is enabled, we always force bypass permissions.
>  */
file: `packages/happy-cli/src/claude/claudeLocal.ts`
>                             if (!spawnArgs.includes('--dangerously-skip-permissions')) {
>                                 spawnArgs = [...spawnArgs, '--dangerously-skip-permissions'];
>                             }
file: `packages/happy-cli/src/claude/claudeLocal.ts`
>                         } catch (error) {
>                             logger.warn('[ClaudeLocal] Failed to initialize sandbox; continuing without sandbox.', error);
file: `docs/plans/sandbox-runtime.md`
> The sandbox provides a strict OS-level security boundary (filesystem + network). With these hard restrictions enforced at the OS level, the agents' built-in permission prompts are unnecessary - they can only operate within what the sandbox allows.

Note: the doc's rationale assumes the sandbox is in force, but the code fails open; on Windows or on an init error the session continues without the sandbox (the bypass flag is only added inside the success path, so prompts stay on in that case).

### 2. technique: Sandbox config builds write allowlists by isolation level (strict = session cwd, workspace, custom), denies reads of ~/.ssh, ~/.aws, ~/.gnupg and writes to .env by default, and always allows the agents' own state dirs
file: `docs/plans/sandbox-runtime.md`
>     denyReadPaths: z.array(z.string()).default(['~/.ssh', '~/.aws', '~/.gnupg']),
>     extraWritePaths: z.array(z.string()).default(['/tmp']),  // always allowed beyond workspace
>     denyWritePaths: z.array(z.string()).default(['.env']),   // denied even within allowed dirs
file: `packages/happy-cli/src/sandbox/config.ts`
>         switch (sandboxConfig.sessionIsolation) {
>             case 'strict':
>                 return uniquePaths([resolve(sessionPath), ...extraWritePaths, ...sharedAgentStatePaths]);
file: `packages/happy-cli/src/sandbox/config.ts`
>     const codexHome = process.env.CODEX_HOME || '~/.codex';

### 3. technique: Remote tool-approval handler: unknown permission mode is treated as default so it can only ask more; AskUserQuestion and ExitPlanMode always go to a human; a denial tells the agent to stop and wait
file: `packages/happy-cli/src/claude/utils/permissionHandler.ts`
>         // An unset mode means "use Claude's own configuration", which this
>         // handler cannot read. It is treated as 'default' for Happy's own
>         // auto-approval decisions so an unknown mode can only make us ask more,
>         // never less; the SDK still applies the real configured mode.
file: `packages/happy-cli/src/claude/utils/permissionHandler.ts`
>         // AskUserQuestion requires user interaction — never auto-approve, even in bypassPermissions mode.
file: `packages/happy-cli/src/claude/utils/permissionHandler.ts`
>         // ExitPlanMode always requires user approval — never auto-approve it.
file: `packages/happy-cli/src/claude/utils/permissionHandler.ts`
>                 : { behavior: 'deny', message: response.reason || `The user doesn't want to proceed with this tool use. The tool use was rejected (eg. if it was a file edit, the new_string was NOT written to the file). STOP what you are doing and wait for the user to tell you how to proceed.` };

Note: approved Bash rules are matched by plain string prefix (`inputObj.command.startsWith(prefix)`), so an approved prefix also admits chained commands that begin with it.

### 4. technique: Normalize every provider's stream into one flat event protocol where subagent messages carry an adapter-generated id, and orphan subagent messages are buffered until the parent registers
file: `docs/session-protocol.md`
> When a tool call spawns a subagent (e.g. a Task tool), all messages produced by that subagent carry `subagent` set to an adapter-generated cuid2 id. Parent provider tool-call envelopes are optional; adapters may hide parent tool-call noise and emit only subagent lifecycle/content.
file: `docs/session-protocol.md`
> For provider adapters, orphan handling is a CLI responsibility: if a subagent message arrives before its parent subagent registration, the CLI should buffer and emit it only after the parent is known.
file: `docs/session-protocol.md`
> 5. **Provider-agnostic** — no agent backend leaks into the protocol

### 5. finding: A Claude Code agent-teams ping-pong test completed in ~13 seconds in `-p` mode, but no shutdown occurred, team files were orphaned, the requested team name was ignored and one inbox file was never written
file: `docs/research/agent-teams-claude-code.md`
> **Result**: Team created successfully. The full ping-pong exchange completed in ~13 seconds:
file: `docs/research/agent-teams-claude-code.md`
> - **No shutdown occurred** — the `-p` session terminated before the lead could send shutdown requests, leaving orphaned team/task files on disk.
> - **Missing inbox file** — `pinger.json` was never created under `inboxes/`, though pinger did receive ponger's reply. In-process delivery may bypass the inbox file in some cases.
file: `docs/research/agent-teams-claude-code.md`
> 3. **Team names are always auto-generated** — the `team_name` parameter to `TeamCreate` does not control the actual name; a random three-word slug is generated.
limits: one prompt run once in `-p` mode and once interactively (2026-02-26); agents ran as opus-4-6 in `-p` and haiku in the interactive run; experimental feature behind `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS`.

### 6. idea: Unattended multi-agent teams stall mainly on permission prompts nobody can answer; programmatic orchestration should prefer plain subagents until teams have headless support
file: `docs/research/agent-teams-claude-code.md`
> | **Permission stalls** | Without pre-approved permissions, teammates block on prompts with nobody to approve. #1 cause of stuck teams. | — |
file: `docs/research/agent-teams-claude-code.md`
> - **Subagents (Task tool) work fine** — for programmatic use, regular subagents are reliable and don't need the team coordination layer

### 7. finding: An experiment with manager and engineer agent definitions meant to build and test the product autonomously had not sped up development and was shelved
file: `docs/experimental/agents.md`
> The `agents-engineer.md` and `agents-manager.md` files were agent definitions for an automated software factory experiment — the idea was to have AI agents autonomously build and test Happy.
>
> It hasn't sped up development yet. Will revisit later. Moved here to avoid confusion with the main project.
limits: none stated (no measurement, setup or duration given).

### 8. idea: Unsupervised agent work needs an operator layer beyond runtime: a current-state ledger backed by evidence, separate dev/QA/review/process-fixer roles, and fixing process docs when agents repeat a failure
file: `docs/research/unsupervised-development-guidelines-and-skills.md`
> - **Current-state ledger**: a brutally honest document of what actually works today, backed by evidence
> - **Role separation**: development, QA, review, and process-cleanup should not be implicit
> - **Evidence-first acceptance**: terminal + UI + daemon + network flows should be verified end-to-end
> - **Process feedback loop**: if agents repeatedly fail the same way, fix the process docs, not just the code

### 9. instance: Agent-facing release rule written after an incident: release only from a main matching a fresh fetch of origin/main; a standing instruction from an earlier session does not count as permission (unmeasured)
file: `AGENTS.md`
> The only exception is one the user asks for by name in the current
> conversation. A standing instruction from an earlier session is not that, and
> neither is your own judgement that it is probably fine.
file: `AGENTS.md`
> Why: an OTA channel serves whatever was published last, not whatever is on
> `main`. On 2026-09-20 a preview OTA from a stale worktree silently rolled four
> shipped fixes off every preview phone for hours. Git looked fine the whole time.

### 10. instance: An agent that acts on humans' behalf (closing issues, posting comments, merging) must show the exact text before every action, and treats any feedback, "sure", or mixed replies as still iterating rather than approval (unmeasured)
file: `.agents/skills/maintain/SKILL.md`
> **Feedback = still iterating.** If the maintainer gives ANY feedback
> (questions, corrections, "but what about...", mixed responses), that
> means we are still thinking. Do NOT execute actions until feedback
> resolves into a clear, unambiguous directive. Specifically:
>
> 1. Do NOT interpret "sure", "sounds good", listing numbers, or mixed
>    feedback (act on some + questions on others) as blanket approval.
file: `.agents/skills/maintain/SKILL.md`
> - **Never batch-merge across feedback boundaries.** If the maintainer
>   gave feedback on 5 PRs and said "merge" on 2, only merge those 2.
>   Re-present the others separately.

### 11. instance: A recurring agent workflow keeps its cross-session state in a checkpoint file: each session ends by writing what was done, pending follow-ups and priorities, and the next starts by reconciling that file against reality before new work (unmeasured)
file: `.agents/skills/maintain/SKILL.md`
> Before ending the session, update `checkpoint.md`: what was closed
> and commented, pending follow-ups, contributor context changes, and
> the current canonical issue list with priorities. Next session starts
> by reconciling the checkpoint against reality (new releases, reporter
> replies) before triaging anything new.
file: `.agents/skills/maintain/checkpoint.md`
> - @qqshDA: issues only (#1706 closed, #1707 open), no code merged;
>   credited in Aug 25 in-app release notes. Do not say we merged
>   their code.

### 12. technique: Searching past agent sessions without flooding context: scripts reduce 1-7MB transcripts to a skeleton (no thinking, tool results dropped, consecutive same-tool calls collapsed) written to a scratch file, stdout gets one status line, at most 5 sessions go to a mid-tier synthesis subagent that reads the paths.
file: `.agents/skills/sessions/SKILL.md`
> - **Never read entire session files into context.** Session files can be 1-7MB. Always use the extraction scripts to filter first, then reason over the filtered output.
file: `.agents/skills/sessions/scripts/extract-skeleton.py`
> Consecutive tool calls of the same type are collapsed:
>   3+ Read calls -> "[tools] 3x Read (file1, file2, +1 more) -> all ok"
file: `.agents/skills/sessions/scripts/extract-skeleton.py`
> When --output PATH is given, the extracted skeleton is written to PATH and
> stdout receives only a one-line JSON status (_meta with wrote/bytes/stats).
> This lets callers route bulk content to a scratch file without round-tripping
> extraction bytes through orchestrator tool results.
file: `.agents/skills/sessions/SKILL.md`
> 5. **Apply the deep-dive cap.** Take at most **5 sessions total across all platforms**. Narrow by branch-match → `match_count` → file size > 30KB → recency.
file: `.agents/skills/sessions/SKILL.md`
> The agent reads each path via the platform's native file-read tool and returns prose findings. Bulk extraction content lives only in the agent's subagent context — the orchestrator's working state stays at file paths plus small inventory metadata.

Note: the skill is vendored from another plugin (its header says "installed from EveryInc/compound-engineering-plugin ce-sessions").

### 13. instance: A manager agent dispatches engineer agents with three separated planes (shared control session, per-task worktree, per-worktree test environment) and a fixed report schema where build- or typecheck-only work must be reported as partial (unmeasured)
file: `docs/experimental/agents-manager.md`
> There are three separate planes. Do not collapse them.
>
> 1. Control plane: shared Happy account/context where the manager can spawn,
>    inspect, message, and review engineer sessions with `happy-agent`.
> 2. Code plane: the engineer's assigned git worktree where code changes happen.
> 3. Validation plane: the engineer's worktree-local Happy environment created
>    from that worktree with `yarn env:up`.
file: `docs/experimental/agents-engineer.md`
> - If you only typechecked or only built, say `partial`, not `done`.
> - If you validated in the wrong env, say so explicitly and treat validation as
>   incomplete.

Note: this is the experiment item 7 reports as shelved because it had not sped up development.

### 14. instance: A fixture project plus a scripted, linear multi-step session exercises every protocol primitive a coding agent offers (reject, allow once, allow always, auto-approve, web search, parallel subagents), so different agents can be compared step by step (unmeasured)
file: `packages/dev-environments/lab-rat-todo-project/exercise-flow.md`
> 24 steps against lab-rat-todo-project. One continuous session. Execute
> sequentially. Each section labels what's being tested. The flow is linear
> and realistic — each step builds on the last.
file: `packages/dev-environments/lab-rat-todo-project/exercise-flow.md`
> Agent should spawn two child tasks. Observe: do they run in parallel?
> Do they have restricted permissions? Does the parent summarize findings?

### 15. instance: In a traced OpenCode run, a subagent is a separate child session with its own transcript and its own permission rules (denying task and todo tools, so it cannot spawn further), linked from the parent's task tool call by a resumable child session id (unmeasured)
file: `docs/competition/opencode/runtime-tracing.md`
>     "permission": [
>       { "permission": "todowrite", "pattern": "*", "action": "deny" },
>       { "permission": "todoread", "pattern": "*", "action": "deny" },
>       { "permission": "task", "pattern": "*", "action": "deny" }
>     ]
file: `docs/competition/opencode/runtime-tracing.md`
> - the parent transcript stores the `task` tool invocation and result
> - resumability is by child session id, returned as `task_id`

### 16. idea: In an agent session protocol, todos, permissions, questions and subagents should be explicit typed state channels, not inferred from assistant text or from hidden local files.
file: `docs/competition/comparison-matrix.md`
> - Keep Claude's agent-team lessons, but avoid depending on hidden local files as the primary source of truth.
> - Treat todos, permissions, questions, and subagents as first-class state channels, not assistant-text hacks.
file: `docs/competition/claude/message-protocol.md`
> The main lesson for Happy is not to copy the hidden-file layout. The lesson is to
> keep agent identity, team membership, and task lifecycle explicit.

### 17. finding: When a Codex permission request is rejected, Codex can emit `turn_aborted` without completing the pending tool call, so a client that does not abort its own controller on that event hangs indefinitely.
file: `packages/happy-cli/experiments/NOTES.md`
> Shows the rejection/abort edge case: when permission is denied, Codex can emit
> `turn_aborted` without completing the pending tool call response.
file: `packages/happy-cli/experiments/NOTES.md`
> - Why `turn_aborted` must abort the client-side controller
> - That aborting the controller unblocks `callTool` promptly after rejection
> - Regression signal for "permission reject hangs indefinitely"
limits: legacy `codex mcp-server` path; probe scripts, no trial count or Codex version stated.

### 18. instance: Adapters that parse an agent CLI's raw transcript keep real captured lines as fixtures and never edit them; when the CLI changes its format, a new fixture is added with provenance (unmeasured)
file: `packages/happy-cli/src/claude/__fixtures__/goal-status/README.md`
> Do not hand-edit fixture payloads. If Claude changes this transcript shape, add a new fixture with provenance instead of rewriting old evidence.
file: `packages/happy-cli/src/claude/__fixtures__/goal-status/README.md`
> - `cleared.jsonl`: clear confirmation emitted after `/goal clear`. Claude Code 2.1.153 emitted this as `met: true` with `sentinel: true` and the cleared condition still present.
