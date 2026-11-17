---
repo: BloopAI__vibe-kanban
url: https://github.com/BloopAI/vibe-kanban
commit: 08064e043c2d78ad123b473257ed867e7ce74768
studied: 2026-11-16
files_read: [README.md, AGENTS.md, crates/executors/src/executors/codex/init_prompt.md, docs/workspaces/index.mdx, crates/executors/src/executors/mod.rs, crates/executors/src/actions/review.rs, crates/executors/src/approvals.rs, crates/executors/src/executors/claude.rs, crates/executors/src/executors/claude/client.rs, crates/executors/src/env.rs, crates/services/src/services/config/mod.rs, crates/review/src/main.rs, crates/review/src/claude_session.rs, crates/mcp/src/task_server/handler.rs, crates/mcp/src/task_server/mod.rs, crates/mcp/src/task_server/tools/mod.rs, crates/mcp/src/task_server/tools/sessions.rs, crates/worktree-manager/src/worktree_manager.rs]
---
Vibe Kanban (now sunsetting) is a Rust + React orchestrator that runs 10+ coding-agent CLIs (Claude Code, Codex, Gemini CLI, etc.) in per-task git-worktree workspaces, with human diff review, approvals, an MCP server for agent-driven orchestration and a PR review tool.

## Items

### 1. technique: A Stop hook blocks the agent from finishing while the worktree has uncommitted changes, returning a reminder prompt plus the git status as the block reason; it approves when stop_hook_active is set so the hook cannot loop.
file: `crates/executors/src/executors/claude/client.rs`
>         if callback_id == STOP_GIT_CHECK_CALLBACK_ID {
>             if input
>                 .get("stop_hook_active")
>                 .and_then(|v| v.as_bool())
>                 .unwrap_or(false)
>             {
>                 return Ok(serde_json::json!({"decision": "approve"}));
>             }
>             let status = self.repo_context.check_uncommitted_changes().await;
>             return Ok(if status.is_empty() {
>                 serde_json::json!({"decision": "approve"})
>             } else {
>                 serde_json::json!({
>                     "decision": "block",
>                     "reason": format!("{}\n{}", self.commit_reminder_prompt, status)
>                 })
>             });
>         }
file: `crates/services/src/services/config/mod.rs`
> pub const DEFAULT_COMMIT_REMINDER_PROMPT: &str = "There are uncommitted changes. Please stage and commit them now with a descriptive commit message.";

### 2. technique: Tiered PreToolUse approval: in plan mode only ExitPlanMode/AskUserQuestion go to a human and everything else auto-approves; in approvals mode every tool except read-only ones (Glob, Grep, NotebookRead, Read, Task, TodoWrite) is routed to human approval.
file: `crates/executors/src/executors/claude.rs`
>         if self.plan.unwrap_or(false) {
>             hooks.insert(
>                 "PreToolUse".to_string(),
>                 serde_json::json!([
>                     {
>                         "matcher": "^(ExitPlanMode|AskUserQuestion)$",
>                         "hookCallbackIds": ["tool_approval"],
>                     },
>                     {
>                         "matcher": "^(?!(ExitPlanMode|AskUserQuestion)$).*",
>                         "hookCallbackIds": [AUTO_APPROVE_CALLBACK_ID],
>                     }
>                 ]),
>             );
>         } else if self.approvals.unwrap_or(false) {
>             hooks.insert(
>                 "PreToolUse".to_string(),
>                 serde_json::json!([
>                     {
>                         "matcher": "^(?!(Glob|Grep|NotebookRead|Read|Task|TodoWrite)$).*",
>                         "hookCallbackIds": ["tool_approval"],
>                     }
>                 ]),
>             );

### 3. technique: A code-review run is given a pointer, not the diff: the prompt names each repo's base commit and the `git diff <base>..HEAD` command to run, and it can optionally resume the authoring session instead of starting fresh.
file: `crates/executors/src/executors/mod.rs`
>     let mut prompt = String::from("Please review the code changes.\n\n");
> 
>     if let Some(repos) = context {
>         for repo in repos {
>             prompt.push_str(&format!("Repository: {}\n", repo.repo_name));
>             prompt.push_str(&format!(
>                 "Review all changes from base commit {} to HEAD.\n",
>                 repo.base_commit
>             ));
>             prompt.push_str(&format!(
>                 "Use `git diff {}..HEAD` to see the changes.\n",
>                 repo.base_commit
>             ));
file: `crates/executors/src/executors/mod.rs`
>         match session_id {
>             Some(id) => {
>                 self.spawn_follow_up(current_dir, prompt, id, None, env)
>                     .await
>             }
>             None => self.spawn(current_dir, prompt, env).await,
>         }

### 4. technique: The PR review tool attaches the authoring agent's conversation as reviewer context: Claude Code sessions are matched to the PR branch by fuzzy branch-slug match, filtered to user and assistant text blocks only (tool_use and tool_result dropped), sorted by timestamp and written to .agent-messages.json in the uploaded repo.
file: `crates/review/src/claude_session.rs`
> /// Concatenate multiple JSONL files into a single JSON array of messages.
> ///
> /// Filters to include only:
> /// - User messages (role = "user")
> /// - Assistant messages with text content (role = "assistant" with content[].type = "text")
> ///
> /// For assistant messages, only text content blocks are kept (tool_use, etc. are filtered out).
file: `crates/review/src/claude_session.rs`
>     // Check if the slug portions match (e.g., "feature-auth" matches "vk/feature-auth")
file: `crates/review/src/main.rs`
>     // If sessions were selected, write .agent-messages.json to repo root
>     if let Some(ref files) = session_files {
>         let json_content = claude_session::concatenate_sessions_to_json(files)?;
>         let agent_messages_path = repo_dir.join(".agent-messages.json");

### 5. technique: Rewinding a conversation: a follow-up can resume a session truncated at a chosen message (--resume-session-at), discarding later turns, rather than appending to the full history.
file: `crates/executors/src/executors/claude.rs`
>         let mut args = vec!["--resume".to_string(), session_id.to_string()];
> 
>         // --resume-session-at truncates Claude's conversation history to the specified
>         // message and continues from there.
>         if let Some(uuid) = reset_to_message_id {
>             args.push("--resume-session-at".to_string());
>             args.push(uuid.to_string());
>         }

### 6. technique: An orchestrator agent drives worker agents through a scoped MCP server: tools are limited to one workspace, the orchestrator may not run a coding turn in its own session, and turns are fire-and-poll (run returns an execution id; get_execution returns status and the final assistant message).
file: `crates/mcp/src/task_server/tools/mod.rs`
>         if matches!(self.mode(), McpMode::Orchestrator)
>             && let Some(scoped_workspace_id) = self.scoped_workspace_id()
>             && scoped_workspace_id != workspace_id
>         {
>             return Err(ToolError::new(
>                 "Operation is outside the configured workspace scope",
file: `crates/mcp/src/task_server/tools/sessions.rs`
>         if self.orchestrator_session_id() == Some(session_id) {
>             return Self::err(
>                 "Cannot run coding agent in the orchestrator session".to_string(),
file: `crates/mcp/src/task_server/tools/sessions.rs`
>         description = "Run a coding agent turn in an existing session and return immediately with the execution process."
file: `crates/mcp/src/task_server/tools/sessions.rs`
>     #[schemars(description = "Final assistant message/summary when execution has finished")]
>     final_message: Option<String>,

### 7. technique: MCP server instructions are generated from the live tool list and tell the agent to read state before writing: "Use list/read tools first when you need IDs or current state", followed by the sorted tool names.
file: `crates/mcp/src/task_server/handler.rs`
>         let mut instruction = format!(
>             "{} Use list/read tools first when you need IDs or current state. TOOLS: {}.",
>             preamble,
>             tool_names.join(", ")
>         );
