---
repo: max-sixty__worktrunk
url: https://github.com/max-sixty/worktrunk
commit: e864cb9ef685701baad487a5a63c3c2c541b490f
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/public/claude-code.md, docs/public/llm-commits.md, skills/wt-switch-create/rationale.md, skills/wt-switch-create/SKILL.md, src/llm.rs, src/commands/config/plugins.rs]
---
Worktrunk is a git-worktree manager CLI built for running several coding agents in parallel, one worktree per agent, with agent-CLI plugins (lifecycle hooks, activity markers, a create-and-enter skill) and LLM-written commit messages. Its skill rationale file is a dense log of live-verified agent-harness behavior and of prompt wordings that failed.

## Items

### 1. technique: Before a diff goes into a commit-message prompt it is held to a 100_000-byte budget: drop lock files first, then cap each file at 50 lines of 500 bytes and add files until the budget is spent, noting omitted files.
file: `src/llm.rs`
> const DIFF_BUDGET: usize = 100_000;
file: `src/llm.rs`
> const MAX_LINES_PER_FILE: usize = 50;
file: `src/llm.rs`
> const MAX_LINE_LEN: usize = 500;
file: `src/llm.rs`
> /// [`DIFF_BUDGET`] passes through unchanged. Over budget, lock-file sections
> /// are dropped; if that isn't enough, each section is truncated (line count
> /// and line length) and sections accumulate in diff order until the budget
file: `src/llm.rs`
> "\n... ({} files omitted, see diffstat)\n",

### 2. technique: Every prompt input gets its own bound, not just the main one: the diffstat is capped at 200 lines and squash prompts list at most 200 commit subjects, with a synthetic entry for the omitted tail.
file: `src/llm.rs`
> const STAT_MAX_LINES: usize = 200;
file: `src/llm.rs`
> /// Maximum squashed commits rendered into a squash prompt; a synthetic
> /// "(N earlier commits omitted)" entry stands in for the older tail. This
> /// bounds the one prompt input the diff budget doesn't cover — subjects from
file: `src/llm.rs`
> const MAX_SQUASH_COMMITS: usize = 200;

### 3. technique: A PermissionRequest hook auto-approves only one narrow call shape (entering a worktree of the cwd's repo at its templated path) and otherwise prints nothing, leaving the human dialog in place; the same hook marks the session as waiting.
file: `src/commands/config/plugins.rs`
> /// - `PermissionRequest` approves an `EnterWorktree` into a worktrunk-managed
> ///   worktree (see [`approves_enter_worktree`]) and otherwise marks the
> ///   session 💬 while the dialog waits. One hook does both because Claude Code
> ///   runs every matching hook in parallel.
file: `skills/wt-switch-create/rationale.md`
> Anything else leaves stdout empty, which leaves the dialog (or, where
> no dialog can show, the denial) in place. The tool's own validation still runs
> after an approval.

### 4. technique: Agent activity is tracked from harness hooks as a per-branch marker in git config: prompt submit sets working, stop/notification/tool-use sets waiting, session end clears it, and marker failures never fail the hook.
file: `src/commands/config/plugins.rs`
> ClaudeHook::UserPromptSubmit {} => set_marker(&project_dir, Some("🤖")),
> ClaudeHook::Notification {} | ClaudeHook::PreToolUse {} | ClaudeHook::Stop {} => {
> set_marker(&project_dir, Some("💬"))
> }
> ClaudeHook::SessionEnd {} => set_marker(&project_dir, None),
file: `src/commands/config/plugins.rs`
> /// Sets or clears the activity marker in the session's launch worktree.
> /// Marker failures never fail a Claude hook.

### 5. finding: Asking the agent to recognize a user's denial from its wording failed: in blind tests every such wording sent the agent into the recovery path, into the worktree the user had just declined; the fix treats any denial as the user's answer by default.
file: `skills/wt-switch-create/rationale.md`
> The default falls on the safe side because denial texts don't
> classify reliably: a typed "no" arrives as the generic `The user doesn't
> want to proceed with this tool use`, naming neither the tool nor the
> confirmation, and in blind tests every wording that asked the agent to
> recognize it — branches labeled by who refused, "the denial reports a
> decision", even that string quoted as an example — sent the agent into the
> recovery, into the worktree the user had just declined.
limits: number of blind tests and models not stated; Claude Code versions in the file header (2.1.173 to 2.1.316), with the instruction to re-verify against current versions.

### 6. finding: In one user's sessions over 45 days, 14 of 16 skill invocations from inside a worktree hit the managed-location rejection and a cd workaround, which led to the design of leaving the old worktree before entering a new one.
file: `skills/wt-switch-create/rationale.md`
> Step 3 used to enter without leaving. A session already in a worktree, which is
> the usual way to reach step 3 since step 2 fails exactly there, then always took
> the managed-location rejection and the `cd` recovery: in one user's recorded
> sessions over 45 days, 14 of 16 invocations from inside a worktree went that
> way.
limits: one user's recorded sessions; 16 invocations.

### 7. finding: Moving a running agent session into another repo does not swap its instructions: three headless Claude Code 2.1.296 sessions kept the launch repo's root AGENTS.md and memory index after re-rooting, so the skill has the agent read the new repo's root files itself.
file: `skills/wt-switch-create/rationale.md`
> Re-rooting into another repo changes the cwd but not the instruction context.
> Verified 2026-10-10 against Claude Code 2.1.296 with three headless sessions.
> Two launched in another repo, then ran `cd` plus `EnterWorktree({path})` or
> `cd` plus `EnterWorktree({name})`; each context still held the launch repo's
> root `AGENTS.md` and auto-memory index, with nothing from the new repo.
file: `skills/wt-switch-create/rationale.md`
> So with a repo argument, the skill has the agent read the new root files after
> entry.
limits: three sessions on one Claude Code version (2.1.296); the source says to re-verify against current versions.

### 8. finding: Skill wording that reads as permission ("authorizes") or only orders steps let the model decide isolation was unneeded and skip worktree creation on read-only tasks; the fix states the invocation itself is the explicit request.
file: `skills/wt-switch-create/rationale.md`
> The recurring failure: handed a research or read-only task, the model decided
> it didn't need isolation and skipped creation. Two wordings fed that. Scope's
> "authorizes" read as permission, inviting a should-I test (user-level rules
> that gate worktree creation behind an explicit request answer it "no"); an
> ordering-only lead ("steps 1–3 come first") doesn't bind a model that decided
> the steps don't apply. So the lead makes the invocation the explicit request
> itself, and Scope states bounds rather than permission.
limits: none stated (no count of failures or models given).

### 9. idea: When an agent hits a boundary only the user can widen, escalate once with the concrete fix rather than silently degrading to a clumsy workaround, and discover the boundary by attempting rather than predicting.
file: `skills/wt-switch-create/rationale.md`
> So when the worktree is unreachable, the skill escalates with the concrete fix
> rather than degrading silently. This is not a predictive guard: the skill
> doesn't refuse to create cross-repo and doesn't guess reachability. It creates,
> attempts entry, and lets a single `cd` reveal reachability — the escalation
> fires only on an actual reset.

### 10. instance: An LLM subcall for a narrow text task is run hermetically: no tools, no system prompt, no thinking, no session persistence, no project hooks or instruction files. (unmeasured)
file: `docs/public/llm-commits.md`
> `--no-session-persistence` prevents the commit conversation from polluting `claude --continue`. `--safe-mode` keeps the run hermetic — no hooks, plugins, MCP, skills, or CLAUDE.md — while leaving authentication working normally
