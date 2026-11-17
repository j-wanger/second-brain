---
repo: agent-of-empires__agent-of-empires
url: https://github.com/agent-of-empires/agent-of-empires
commit: ff0a5e3602b4d054f5b0bc80678e816fb99b432d
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CONTEXT.md, docs/agents/domain.md, docs/development/adding-agents.md, docs/development/internals/structured-view.md, docs/guides/sandbox.md, docs/guides/session-resume.md, docs/guides/repo-config.md, src/tmux/detect/mod.rs, src/tmux/detect/manifests/claude.toml, src/acp/acp_client/watchdog.rs, src/server/session_spawn.rs]
---
Rust session manager that runs many coding agents (Claude Code, Codex, Gemini and others) in parallel, each in a persistent tmux session with optional git worktree and container isolation, and observes and steers them from a TUI, web dashboard, CLI or ACP-based structured view.

## Items

### 1. technique: Agent status (running, waiting, idle) is inferred from terminal output by per-agent rule manifests of state, screen region, priority and matcher; the highest-priority match wins, and the agent's hook-written status is just another rule
file: `src/tmux/detect/mod.rs`
> //! Manifest-driven pane status detection: each agent's rules
> //! (`manifests/<agent>.toml`) name a state, a screen [`region`], a priority and
> //! a matcher; the highest matching priority wins. The hook file is a rule too.
file: `docs/development/adding-agents.md`
> Rules are `{id, state, priority, region, matcher}` and the highest-priority match wins, so a new case is a row rather than another branch. The hook file is a rule too (`region = "hook"`), which is what lets a blocking prompt on screen outrank a `running` write.
file: `src/tmux/detect/manifests/claude.toml`
> # The `AskUserQuestion` selection UI.
> [[rules]]
> id = "ask_user_question"
> state = "waiting"
> priority = 980

### 2. technique: A silent-orphan watchdog ends a turn whose agent stopped streaming without closing it: after 120 s of no progress, or 20 s once end-of-turn cost accounting arrives, with a 30-minute floor while compaction or other off-protocol work runs
file: `src/acp/acp_client/watchdog.rs`
> const SILENT_ORPHAN_GRACE_DEFAULT: Duration = Duration::from_secs(120);
>
> /// Grace floor for work that continues without ACP progress. Finite so a
> /// real wedge still recovers.
> pub(super) const OFF_PROTOCOL_WORK_GRACE_FLOOR: Duration = Duration::from_secs(30 * 60);
>
> /// Grace after end-of-turn accounting arrives without a PromptResponse.
> const SILENT_ORPHAN_FAST_GRACE_DEFAULT: Duration = Duration::from_secs(20);
file: `docs/development/internals/structured-view.md`
> 3. **Silent-orphan watchdog (daemon).** The adapter finished streaming but never sent the `PromptResponse` that closes `session/prompt`. It fires only when no tool call is in flight, at least one progress notification has arrived, and none has arrived for `silent_orphan_grace_secs` (120, dropping to a fixed 20s once a cost-populated `UsageUpdate` lands).

### 3. technique: Repository-supplied lifecycle hooks and project-local MCP servers run only after the developer approves them; the approval is stored as a hash, so a changed command needs approval again
file: `docs/guides/repo-config.md`
> AoE prompts before running repo hooks and stores trust decisions globally, shared across profiles. Changed commands require approval again. The same gate covers [project-local MCP servers](mcp-servers.md#project-local-servers-need-repo-trust).
file: `src/server/session_spawn.rs`
>         if let Some((hooks_hash, mcp_hash)) = &hook_plan.trust_write {
>             crate::session::config::repo_config::trust_repo(

### 4. instance: Resuming an agent conversation uses only an authoritative, pane-scoped identity capture and refuses rather than guessing; it never picks a conversation by recency or lets a repository grant itself another conversation store (unmeasured)
file: `docs/guides/session-resume.md`
> AoE never scans a shared store or infers an identity from recency.
file: `docs/guides/session-resume.md`
> Repository overrides are refused because a repository must not grant itself access to another native conversation store.

### 5. instance: Sandboxed agents each get a private per-session config and history store, sharing only the credential file, so parallel agents cannot read or claim each other's conversations (unmeasured)
file: `docs/guides/sandbox.md`
> A sandboxed session runs its agent in a private container with the project mounted at `/workspace`. Agent credentials are seeded into a private per-session store; containers do not share writable agent history.
file: `docs/guides/session-resume.md`
> Sandbox config and conversation stores are staged per AoE instance, including custom `agent_config_dir` roots, and a cross-process lease guards each managed store, so two sessions in the same directory cannot claim each other's conversation.

### 6. instance: A root CONTEXT.md glossary (each term with words to avoid) plus ADRs is the domain context agents read before exploring, created lazily and skipped silently when absent (unmeasured)
file: `docs/agents/domain.md`
> If any of these files don't exist, **proceed silently**. Don't flag their absence; don't suggest creating them upfront.
file: `CONTEXT.md`
> **Session**:
> One managed agent run together with its saved state: title, project, status, view, flags. The unit the user creates, attaches to, trashes and restores.
> _Avoid_: Instance, agent session
