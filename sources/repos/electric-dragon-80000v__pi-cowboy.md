---
repo: electric-dragon-80000v__pi-cowboy
url: https://github.com/electric-dragon-80000v/pi-cowboy
commit: f0e50f2f229b9214e7ebfbff85e8d26eec6a565b
studied: 2026-11-16
files_read: [README.md, "docs/Orchestrator Templates.md", docs/Configuration.md, orchestrators/with-code-review.toml, agents/explore.toml, src/prompt/subagent-system-prompt.ts, src/subagent/deliverable.ts, src/agents/handover.ts, src/agents/handover-export.ts, src/spawn/sandbox.ts]
---
A multi-agent orchestrator extension for the pi coding agent that spawns background sub-agents (pi, Claude Code, Codex, OpenCode) in terminal panes, each in its own copy-on-write git worktree and branch, and merges, steers, hands over and cleans them up from the parent session.

## Items

### 1. technique: Sub-agent system prompts are compiled in a fixed order (shared prefix, identity, skills, branch/steering/deliverable contract, orchestrator guidance last); the task itself is never in the system prompt but sent as the pane's first message.
file: `src/prompt/subagent-system-prompt.ts`
> * Compile one spawn's standing system prompt. Composition order is fixed:
>  * shared prefix, identity, skills, spawn contract (branch, steering,
>  * deliverable), orchestrator guidance LAST. The task itself is never here;
>  * it is the pane's initial message.

### 2. technique: A sub-agent's deliverable is a file it writes once as its last action; the parent derives the path independently and treats the report as final only when the file's mtime stops changing, so the prompt tells the child to verify before writing.
file: `src/prompt/subagent-system-prompt.ts`
>     "That write is your last action. The parent session reads the file as your deliverable as soon as it stops changing, so an edit or a rewrite after it is announced to the parent as a separate report. Verify before you write, not after; then reply with a one-line confirmation.",
file: `src/subagent/deliverable.ts`
> * The deliverable as the run's result file. Parent and child derive the path
>  * independently (`subagentResultFileFor`), so no path ever travels between them.

### 3. technique: Every sub-agent is told mid-run steering outranks its original prompt and must disclose any steering-caused divergence in its final report, so the orchestrator can tell requested changes from scope slip.
file: `src/prompt/subagent-system-prompt.ts`
>     "- Always treat mid-run steering and follow-up instructions as having higher priority than your original initial prompt.",
>     "- In your final report (written to the result file), you MUST explicitly disclose any steering or direction changes you received during implementation.",

### 4. technique: Cross-harness session handover renders the old session as a plain transcript task (user/assistant turns from the latest compaction on; thinking and tool calls dropped), quotes it after an instruction to read the workspace, and refuses if over 0.5 of records are unparseable.
file: `src/agents/handover.ts`
>  * Complete one harness's classified native records into the handover artifact.
>  * The include/exclude decision lives here, not in a reader: `user` and
>  * `assistant` become turns, `compaction` becomes the summary the transcript
>  * starts from, and `thinking`, `tool-call` and `other` are left out.
file: `src/agents/handover.ts`
>  * The task text the next run launches with. It is an ordinary task file — the
>  * target harness reads it exactly as it reads any other, because the handover
>  * is a prompt, not a protocol. The session is quoted last, after the
>  * instruction to read the checkout, so the next harness reads the workspace
>  * before it reads the session.
file: `src/agents/handover.ts`
> export const DEFAULT_MAX_EXCLUDED_RATIO = 0.5;

### 5. technique: Spawn and queue notifications injected into the parent session are templated to stop the orchestrator model from polling, checking status, or re-delegating a task that is queued behind the concurrency limit.
file: `orchestrators/with-code-review.toml`
> Success! You delegated to an agent. A notification will arrive when done - USER: do not poll, don't check status and don't duplicate the delegated work!{{#has_worktree}}
file: `orchestrators/with-code-review.toml`
> Agent QUEUED — the concurrency limit is reached ({{queue_running}} {{queue_running_label}} already spawned), so this task is waiting for a slot. It is NOT spawned yet: the process has not started. It will start automatically when another agent settles; you'll get a message when it starts and when it settles. Do NOT re-delegate — this task IS in flight.{{#has_worktree}}

### 6. finding: Copy-on-write worktrees for parallel agents took 75 MiB on disk including untracked files, versus 479 MiB for a plain git worktree without them and 27 GiB with them, on a repo of 153,607 files.
file: `README.md`
> The numbers below come from a Git repository on macOS with 153,607 files in total (479 MiB tracked, 27 GiB total including untracked files):
file: `README.md`
> | Pi-cowboy's copy-on-write                      | yes ✅              | 75 MiB       |
> | Classic `git worktree add`                     | no ❌               | 479 MiB      |
> | Classic `git worktree add` + copy of untracked | yes ✅              | 27 GiB       |
limits: one repository on macOS (APFS); single measurement; ext4 has no copy-on-write and falls back to checkout.

### 7. instance: Decompose work into small focused subtasks, one agent per subtask on its own branch, on the claim that a long list of expectations invites drift and over-engineering and per-branch output can be reviewed and merged separately. (unmeasured)
file: `README.md`
> Give each agent a smaller, isolated subtask. A single task with clear instructions leaves little room for error, whereas a long list of expectations invites drift and over-engineering. Because each agent commits to its own branch, you can review and merge each subtask on its own.

### 8. instance: Agent resource cleanup is conservative by default: it refuses running agents, keeps worktrees with uncommitted changes, deletes branches only when merged, and only a human menu action, never the agent's tool, can force removal. (unmeasured)
file: `README.md`
> Cleanup is safe by default: it refuses to touch an agent that is still running, keeps any worktree that still has uncommitted changes, and deletes the branch only if it has already been merged.
file: `README.md`
> This override lives in the menu only — the `cleanup_cowboy_agent` tool never forces, and the menu only offers it for a settled agent, never one it still lists as running.
