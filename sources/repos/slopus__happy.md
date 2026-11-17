---
repo: slopus__happy
url: https://github.com/slopus/happy
commit: e68ac4001dc7b96bc4468c34fc179ef1e8cd79c8
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/permission-resolution.md, docs/research/unsupervised-development-guidelines-and-skills.md, docs/research/agent-teams-claude-code.md, docs/plans/agent-testing-layers.md, docs/plans/sandbox-runtime.md, docs/experimental/agents.md, docs/session-protocol.md, packages/happy-cli/src/sandbox/config.ts, packages/happy-cli/src/claude/claudeLocal.ts, packages/happy-cli/src/claude/utils/permissionMode.ts, packages/happy-cli/src/claude/utils/permissionHandler.ts, packages/happy-cli/src/claude/utils/systemPrompt.ts, packages/happy-cli/src/claude/utils/generateHookSettings.ts]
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
