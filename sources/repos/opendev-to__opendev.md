---
repo: opendev-to__opendev
url: https://github.com/opendev-to/opendev
commit: d32c660e4eed1a8e988d1fd58da88e41ba641d08
studied: 2026-11-16
files_read: [README.md, migration_docs/CONTEXT_ENGINEERING.md, docs/system-prompt-and-reminder-redesign.md, docs/subagent-execution-model.md, crates/opendev-context/src/compaction/levels.rs, crates/opendev-context/src/compaction/mod.rs, crates/opendev-context/src/compaction/compactor/stages.rs, crates/opendev-context/src/compaction/compactor/summary.rs, crates/opendev-context/src/compaction/artifacts.rs, crates/opendev-context/src/validated_list.rs, crates/opendev-agents/src/doom_loop.rs, crates/opendev-agents/templates/reminders.md, crates/opendev-agents/src/react_loop/loop_state.rs, crates/opendev-agents/src/attachments/mod.rs, crates/opendev-agents/src/attachments/collectors/todo_state.rs, crates/opendev-agents/templates/system/main/main-output-awareness.md, crates/opendev-agents/templates/system/main/main-reminders-note.md, crates/opendev-agents/templates/system/critique.md, crates/opendev-config/src/migration.rs, docs/architecture.md, docs/debug-subagent-spinner-cap.md, docs/agent-framework-adaptation.md, migration_docs/SUBAGENT_ARCHITECTURE.md, migration_docs/PROMPT_SYSTEM.md, ROADMAP.md, .jules/sentinel.md, crates/opendev-agents/src/skills/builtin/dream.md, crates/opendev-agents/src/memory_consolidation.rs, crates/opendev-agents/src/attachments/collectors/memory_selector.rs, crates/opendev-agents/src/attachments/collectors/memory.rs, crates/opendev-agents/src/attachments/collectors/session_memory.rs, crates/opendev-history/src/sidechain/reader.rs, crates/opendev-agents/src/subagents/runner/mod.rs, crates/opendev-agents/templates/subagents/subagent-verification.md, crates/opendev-agents/templates/system/main/main-auto-memory.md, crates/opendev-agents/templates/tools/tool-search-tools.md, crates/opendev-agents/templates/system/compaction.md, crates/opendev-agents/templates/system/main/main-scratchpad.md, crates/opendev-agents/templates/system/main/main-error-recovery.md, crates/opendev-agents/templates/system/main/main-subagent-guide.md, crates/opendev-tools-impl/src/agents/tool_search.rs, crates/opendev-tools-core/src/registry/mod.rs, crates/opendev-tools-core/src/registry/execution.rs, crates/opendev-tools-core/src/sanitizer.rs, crates/opendev-cli/src/runtime/mod.rs, crates/opendev-agents/src/react_loop/helpers/analysis.rs, crates/opendev-tools-impl/src/agents/spawn.rs, crates/opendev-agents/src/prompts/composer/mod.rs, crates/opendev-http/src/adapters/anthropic/request.rs, crates/opendev-agents/src/react_loop/compaction.rs]
deepened: 2026-11-16
---
A terminal coding agent in Rust (ported from Python) with parallel sub-agents run as async tasks in one process, per-workflow model bindings, staged context compaction, loop detection and per-turn live-state reminders.

## Items

### 1. technique: Staged compaction by context fill: warn at 70%, mask old tool results at 80% (keep last 6; last 3 at 90%), prune old outputs at 85% keeping 40_000 tokens of recent ones, full LLM compaction at 99%; skill, plan and read_file outputs are protected.
file: `crates/opendev-context/src/compaction/levels.rs`
>     /// 70%: Warning logged, tracking begins.
>     Warning,
>     /// 80%: Progressive observation masking.
>     Mask,
>     /// 85%: Fast pruning of old tool outputs.
>     Prune,
>     /// 90%: Aggressive masking + trimming.
>     Aggressive,
>     /// 99%: Full LLM-powered compaction.
>     Compact,
file: `crates/opendev-context/src/compaction/compactor/stages.rs`
>         let recent_threshold = match level {
>             OptimizationLevel::Mask => 6,
>             OptimizationLevel::Aggressive => 3,
>             _ => return,
>         };
file: `crates/opendev-context/src/compaction/compactor/stages.rs`
>                 serde_json::Value::String(format!(
>                     "[ref: tool result {tool_call_id} — see history]"
>                 )),
file: `crates/opendev-context/src/compaction/mod.rs`
> /// Token budget to protect from pruning (recent tool outputs).
> pub const PRUNE_PROTECTED_TOKENS: u64 = 40_000;
>
> /// Tool types whose outputs survive compaction pruning.
> pub const PROTECTED_TOOL_TYPES: &[&str] = &[
>     "skill",
>     "invoke_skill",
>     "present_plan",
>     "read_file",

### 2. technique: Sessions over 500 messages keep the first message and last 50 verbatim and replace the middle with a summary plus an index of files touched (operations per path), so the agent keeps file awareness after compaction.
file: `crates/opendev-context/src/compaction/mod.rs`
> /// Sliding window: number of recent messages to keep verbatim.
> pub const SLIDING_WINDOW_RECENT: usize = 50;
>
> /// Sliding window: message count threshold to activate.
> pub const SLIDING_WINDOW_THRESHOLD: usize = 500;
file: `crates/opendev-context/src/compaction/compactor/summary.rs`
>         let summary_text = Self::fallback_summary(middle);
>         let artifact_summary = self.artifact_index.as_summary();
file: `crates/opendev-context/src/compaction/artifacts.rs`
>         let mut lines = vec!["## Artifact Index (files touched this session)".to_string()];

### 3. technique: Doom-loop detector hashes each tool call (name + arguments), keeps the last 20, flags any 1- to 3-step cycle repeated 3 times, and escalates: redirect nudge, then step-back nudge, then force-stop with context compaction.
file: `crates/opendev-agents/src/doom_loop.rs`
> /// Maximum cycle length to check (1-step, 2-step, 3-step).
> const MAX_CYCLE_LEN: usize = 3;
>
> /// How many repetitions of a cycle constitute a doom loop.
> const DOOM_LOOP_THRESHOLD: usize = 3;
>
> /// Maximum number of recent fingerprints to retain.
> const MAX_RECENT: usize = 20;
file: `crates/opendev-agents/src/doom_loop.rs`
>             DoomLoopAction::ForceStop => RecoveryAction::CompactContext,
file: `crates/opendev-agents/templates/reminders.md`
> You have been stuck in a loop despite a previous warning. Your current approach is not working. STOP entirely. Re-read the original task, identify which assumption is wrong, and choose a completely different strategy. If you cannot proceed, explain what is blocking you.

### 4. technique: Pluggable per-turn collectors read live runtime state (todo items, plan mode) before each LLM call and inject it as system-reminder messages, each gated by a turn-count cadence; a separate scheduler nudges after 10 turns without a successful tool.
file: `crates/opendev-agents/src/attachments/mod.rs`
> //! Pluggable collectors gather live runtime state (todos, git, plan mode, etc.)
> //! before each LLM call and inject it as `<system-reminder>` messages via the
> //! existing `inject_system_message()` infrastructure.
file: `crates/opendev-agents/src/attachments/mod.rs`
>     /// Check if enough turns have passed since the last fire.
>     pub fn should_fire(&self, turn: usize) -> bool {
>         let last = self.last_fired.load(Ordering::Relaxed);
>         turn.saturating_sub(last) >= self.interval
>     }
file: `crates/opendev-agents/src/react_loop/loop_state.rs`
>                 name: "task_proactive_reminder",
>                 turns_since_reset: 10,
>                 turns_between: 10,

### 5. technique: A validated message list tracks pending tool-call ids and fills any missing tool result with a synthetic error before the next message, so the transcript sent to the API never has an unpaired tool call.
file: `crates/opendev-context/src/validated_list.rs`
> /// Synthetic error message for incomplete tool results.
> pub const SYNTHETIC_TOOL_RESULT: &str =
>     "Error: Tool execution result was lost. The tool may have been interrupted or crashed.";
file: `migration_docs/CONTEXT_ENGINEERING.md`
> Auto-completes pending tool results with synthetic errors when a new user or assistant message arrives before all tool results are supplied.

### 6. instance: The system prompt tells the agent that injected tags are unrelated to the message they sit in, and that tool results may be cleared, so it should write down what it needs (unmeasured).
file: `crates/opendev-agents/templates/system/main/main-reminders-note.md`
> - Tool results and user messages may include `<system-reminder>` or other tags. Tags contain information from the system. They bear no direct relation to the specific tool results or user messages in which they appear.
file: `crates/opendev-agents/templates/system/main/main-output-awareness.md`
> When working with tool results, write down any important information you might need later in your response, as the original tool result may be cleared later.

### 7. finding: A context-key mismatch ("is_git_repo" vs "in_git_repo") silently kept 5 conditional system-prompt sections from ever loading; fixing it added ~2,000 tokens of previously invisible guidance.
file: `docs/system-prompt-and-reminder-redesign.md`
> `build_system_prompt()` in `tools.rs` inserted `"is_git_repo"` into the context HashMap, but `factories.rs` checked `ctx_bool("in_git_repo")`. This mismatch meant **5 conditional sections were dead code** — git workflow, subagent guide, task tracking, and all provider-specific sections never loaded.
file: `docs/system-prompt-and-reminder-redesign.md`
> **Impact**: Git workflow, subagent guide, task tracking, and provider-specific sections now actually load into the system prompt. This alone added ~2,000 tokens of previously invisible guidance.
limits: one observed bug in this codebase; token count approximate; no measurement of effect on agent behavior.

### 8. instance: README advertises a separate Self-Critique model slot, but the config migration removes the critique model as never consumed by any runtime path; per-workflow model binding is real for compaction (unmeasured).
file: `README.md`
> Five workflow slots — **Normal** (execution), **Thinking** (reasoning), **Compact** (context summarization), **Self-Critique** (output verification), and **VLM** (vision) — each bind independently to any LLM you configure.
file: `crates/opendev-config/src/migration.rs`
> /// - Moves `model_compact` / `model_compact_provider` into `agents.compact`
> /// - Removes `model_critique` / `model_critique_provider` (dead code, never
> ///   consumed by any runtime path)

### 9. technique: Memory retrieval: a cheap-model side query picks up to 5 memory files from a manifest of type, filename, age and description; each file is capped at 4096 bytes, injection at 60 KB per session, already-surfaced files are skipped, and it falls back to the MEMORY.md index.
file: `crates/opendev-agents/src/attachments/collectors/memory.rs`
> /// Maximum bytes per individual memory file.
> const MAX_FILE_BYTES: usize = 4096;
> /// Maximum number of memories to select per query.
> const MAX_SELECTIONS: usize = 5;
> /// Cumulative byte limit per session (60 KB).
> const MAX_SESSION_BYTES: usize = 60 * 1024;
file: `crates/opendev-agents/src/attachments/collectors/memory.rs`
>             format!("- [{}] {} ({}): {}", e.file_type, e.filename, date, desc)
file: `crates/opendev-agents/src/attachments/collectors/memory.rs`
>             if surfaced.contains(filename) {
>                 continue;
>             }
file: `crates/opendev-agents/src/attachments/collectors/memory_selector.rs`
> You select memories relevant to the current coding task. \
> Given a list of memory files with descriptions, return a JSON array of filenames \
> (max 5) that are most relevant to the user's query. Return [] if none are relevant. \

### 10. technique: Injected memories carry an age note: from 7 to 30 days old "may be outdated, verify before acting", older a warning to verify against current code; the memory prompt adds that a memory is a claim about when it was written and named paths and functions must be checked first.
file: `crates/opendev-agents/src/attachments/collectors/memory.rs`
>         7..=30 => Some(format!(
>             "Updated {days_ago} days ago \u{2014} may be outdated, verify before acting on this"
>         )),
>         _ => Some(format!(
>             "WARNING: Last updated {days_ago} days ago. Verify against current code before relying on this."
>         )),
file: `crates/opendev-agents/templates/system/main/main-auto-memory.md`
> A memory is a claim about what was true *when it was written*. Before acting on it:
> - If it names a file path: verify the file exists
> - If it names a function or flag: grep for it
> - If the memory conflicts with what you observe now: trust current state and update the stale memory

### 11. technique: Session notes are written automatically every 50K cumulative input tokens: a cheap model summarises the last 30 messages (2000 chars each) into state, files, errors, learnings and worklog sections, saved as a `type: session` memory; only a one-line notice enters context.
file: `crates/opendev-agents/src/attachments/collectors/session_memory.rs`
> /// Token threshold interval: extract notes every 50K input tokens.
> const TOKEN_THRESHOLD_INTERVAL: u64 = 50_000;
> /// Maximum number of recent messages to send for extraction.
> const MAX_MESSAGES_FOR_EXTRACTION: usize = 30;
> /// Maximum characters of message content to send per message.
> const MAX_CHARS_PER_MESSAGE: usize = 2000;
file: `crates/opendev-agents/src/attachments/collectors/session_memory.rs`
>             // Return a brief notification (not the full notes — those are on disk)
>             Some(Attachment {
>                 name: "session_memory",
>                 content: "Session notes have been auto-saved to memory.".to_string(),

### 12. technique: A "dream" consolidation runs at session start when 24 hours have passed and at least 5 session notes exist, under a lock file: up to 20 notes are backed up, merged by a cheap model into one `type: project` memory and deleted; user and reference memories are never touched.
file: `crates/opendev-agents/src/memory_consolidation.rs`
> //! Periodically merges session notes and stale memories into durable topic
> //! files. Triggered at session start when:
> //! - At least 24 hours since last consolidation
> //! - At least 5 `type: session` memory files exist
> //! - No concurrent consolidation (lock file guard)
> //!
> //! The process backs up files before modifying them and never touches
> //! `user` or `reference` type memories (those are atomic and personal).
file: `crates/opendev-agents/src/memory_consolidation.rs`
> /// Maximum number of session files to process in one consolidation.
> const MAX_FILES_PER_RUN: usize = 20;

### 13. instance: Code shows the memory writers probably never get model text: note extraction and consolidation both go through a selector call that parses the reply as a JSON array of filenames, so a markdown reply errors; extraction then writes nothing and consolidation concatenates notes. The Anthropic key is also sent to the OpenAI URL (unmeasured).
file: `crates/opendev-agents/src/attachments/collectors/memory_selector.rs`
>         let filenames: Vec<String> = serde_json::from_str(content.trim())?;
>         Ok(filenames)
file: `crates/opendev-agents/src/attachments/collectors/session_memory.rs`
>             .select_with_prompt(&conversation, "Extract session notes", EXTRACTION_PROMPT)
file: `crates/opendev-agents/src/memory_consolidation.rs`
>             // Fallback: simple concatenation when no LLM is available
file: `crates/opendev-agents/src/attachments/collectors/memory_selector.rs`
>     match provider {
>         "fireworks" => "https://api.fireworks.ai/inference/v1/chat/completions",
>         _ => "https://api.openai.com/v1/chat/completions",
>     }

### 14. instance: The memory prompt defines four memory types (user, feedback, project, reference), asks feedback and project memories to lead with the rule then Why and How to apply, and forbids saving what code, git history or AGENTS.md already hold (unmeasured).
file: `crates/opendev-agents/templates/system/main/main-auto-memory.md`
> - **Body format**: Lead with the rule, then `**Why:**` (the reason) and `**How to apply:**` (when it kicks in)
file: `crates/opendev-agents/templates/system/main/main-auto-memory.md`
> ## What NOT to save
>
> - Code patterns, architecture, file paths — derivable from reading current code
> - Git history, recent changes — use `git log` / `git blame`
> - Debugging solutions — the fix is in the code, context in the commit message
> - Anything already in AGENTS.md or project docs

### 15. technique: Tool deferral: only nine core tools are sent with every call; the rest are listed by name and their schemas fetched with a ToolSearch tool, by `select:` names or a keyword score (name match 3, description match 1), which activates them for later turns.
file: `crates/opendev-cli/src/runtime/mod.rs`
>         // Mark core tools — always included in every LLM API call.
>         // All other tools are deferred and loaded on-demand via ToolSearch.
>         tool_registry.mark_core_tools(&[
file: `crates/opendev-tools-impl/src/agents/tool_search.rs`
>                         if name_lower.contains(term) {
>                             score += 3; // Name match is worth more
>                         } else if desc_lower.contains(term) {
>                             score += 1;
>                         }
file: `crates/opendev-agents/templates/tools/tool-search-tools.md`
> - MCP tool schemas are NOT loaded by default to save context tokens — you MUST search for them first before attempting to use any MCP tool

### 16. technique: Tool output is truncated per tool before it enters context (Bash keeps the tail 8000 chars, Read the head 15000, Grep 10000, MCP 8000, errors 2000) with a marker; code to spill the full output to a file exists, but the registry never sets an overflow directory.
file: `crates/opendev-tools-core/src/sanitizer.rs`
>     rules.insert("Bash".into(), TruncationRule::tail(8000));
>     rules.insert("run_command".into(), TruncationRule::tail(8000));
>     rules.insert("Read".into(), TruncationRule::head(15000));
>     rules.insert("read_file".into(), TruncationRule::head(15000));
>     rules.insert("Grep".into(), TruncationRule::head(10000));
file: `crates/opendev-tools-core/src/sanitizer.rs`
> /// Maximum characters for error messages.
> const ERROR_MAX_CHARS: usize = 2000;
>
> /// Default truncation rule for MCP tools.
> fn mcp_default_rule() -> TruncationRule {
>     TruncationRule::head(8000)
> }
file: `crates/opendev-tools-core/src/sanitizer.rs`
>             "\n\n[truncated: showing {} of {} chars, strategy={}]",
file: `crates/opendev-tools-core/src/registry/mod.rs`
>     /// Optional directory for overflow file storage.
>     #[allow(dead_code)]
>     overflow_dir: Option<std::path::PathBuf>,

### 17. technique: Tool dispatch absorbs model mistakes: an unknown tool name gets "Did you mean" suggestions, camelCase parameters are normalised, an identical call in the same turn returns the cached result, and schema-invalid arguments come back as a list asking the model to fix them.
file: `crates/opendev-tools-core/src/registry/execution.rs`
>     /// 1. Look up tool (with fuzzy name matching)
>     /// 2. Normalize parameters (camelCase -> snake_case, path resolution)
>     /// 3. Check dedup cache — return cached result if identical call in same turn
>     /// 4. Validate parameters against the tool's JSON Schema
file: `crates/opendev-tools-core/src/registry/execution.rs`
>                     format!(". Did you mean: {}?", suggestions.join(", "))
file: `crates/opendev-tools-core/src/registry/execution.rs`
>                         "The {} tool was called with invalid arguments:\n  - {}\nPlease fix the arguments and try again.",

### 18. technique: A subagent's result is capped at 50 KB for the parent (head and tail kept, with a warning), marked partial when interrupted, and carries a warning when the subagent made at most one tool turn, telling the parent to call the tool directly next time.
file: `crates/opendev-tools-impl/src/agents/spawn.rs`
>                 if interrupted {
>                     output.push_str("[WARNING: subagent was interrupted — result is partial]\n\n");
>                 }
>
>                 const MAX_SUBAGENT_OUTPUT: usize = 50 * 1024;
file: `crates/opendev-agents/src/react_loop/helpers/analysis.rs`
>         if tool_turn_count <= 1 {
>             Some(format!(
>                 "\n\n[SHALLOW SUBAGENT WARNING] This subagent only made \
>                  {tool_turn_count} tool call(s). Spawning a subagent for a task \
>                  that requires ≤1 tool call is wasteful — you should have used a \
>                  direct tool call instead. For future similar tasks, use read_file, \
>                  search, or list_files directly rather than spawning a subagent."

### 19. instance: The subagent guide prompt says parallel subagents must be issued in one response with non-overlapping tasks, rules out subagents for work of one or two tool calls, and asks the parent to merge results by topic rather than per agent (unmeasured).
file: `crates/opendev-agents/templates/system/main/main-subagent-guide.md`
> **CRITICAL**: When spawning multiple subagents for independent work, make ALL Agent calls in the SAME response. This is the ONLY way to get parallel execution. If you make them in separate responses, they run sequentially.
file: `crates/opendev-agents/templates/system/main/main-subagent-guide.md`
> Each parallel subagent MUST have a distinct, non-overlapping task. Split by directory, module, or question — never give the same task description to multiple agents.
file: `crates/opendev-agents/templates/system/main/main-subagent-guide.md`
> - Any task achievable in 1-2 tool calls — subagent overhead is never justified for these
file: `crates/opendev-agents/templates/system/main/main-subagent-guide.md`
> - Synthesize all results into a single unified response organized by topic, not by agent

### 20. technique: LLM compaction uses a fixed prompt: reason first in `<analysis>` tags, then fill a template (objective, decisions with rationale, files, commands, all user messages verbatim, progress, errors, working state, and a next step anchored by a quote of the user), under 800 words.
file: `crates/opendev-agents/templates/system/compaction.md`
> First, wrap your analysis in `<analysis>` tags to reason about what matters before producing the summary.
file: `crates/opendev-agents/templates/system/compaction.md`
> ## User Messages
> <Preserve ALL non-tool-result user messages verbatim or near-verbatim. These represent the user's explicit instructions and must not be lost.>
file: `crates/opendev-agents/templates/system/compaction.md`
> <The IMMEDIATE next action to take. This must be DIRECTLY in line with the user's most recent explicit request. Include a direct quote from the user's message to anchor this. If there is any ambiguity about what to do next, note it here.>
file: `crates/opendev-agents/templates/system/compaction.md`
> - Keep the total summary under 800 words — be concise but never sacrifice critical context
file: `crates/opendev-agents/src/react_loop/compaction.rs`
>         comp.build_compaction_payload(&api_msgs, SYSTEM_COMPACTION, compact_model)

### 21. technique: Agent-team messages go through a file mailbox that is drained once before each run of a member's loop, not per iteration; each message is injected as a user-role message naming the sender, and a shutdown request tells the member to wrap up and call task_complete.
file: `crates/opendev-agents/src/subagents/runner/mod.rs`
>             opendev_runtime::MessageType::ShutdownRequest => format!(
>                 "[TEAM SHUTDOWN REQUEST from '{}']: {}\n\
>                  Wrap up your current work and call task_complete.",
file: `crates/opendev-agents/src/subagents/runner/mod.rs`
>                 format!("[Message from teammate '{}']: {}", msg.from, msg.content)
file: `docs/agent-framework-adaptation.md`
> Messages are drained once before each react loop execution, not during each iteration. This is simpler and sufficient — team members are typically short-lived agents.

### 22. instance: The docs describe cache-aware prompts (static sections cached, dynamic ones not) and the composer has a two-part split, but outside tests only a benchmark calls it; the Anthropic adapter puts `cache_control` on the last user message only (unmeasured).
file: `docs/system-prompt-and-reminder-redesign.md`
> 5. **Cache-aware composition**: Static sections (identity, policies, tools) are cached globally; dynamic sections (session context, reminders) are not cached.
file: `crates/opendev-agents/src/prompts/composer/mod.rs`
>     /// Compose prompt split into stable (cacheable) and dynamic parts.
>     ///
>     /// For Anthropic prompt caching: the stable part gets cache_control,
>     /// the dynamic part changes per session/turn.
file: `crates/opendev-http/src/adapters/anthropic/request.rs`
>     /// Add cache_control to the last user message if caching is enabled.

### 23. instance: A read-only verification subagent is prompted to be adversarial: find problems rather than confirm the change works, and report each check as PASS, FAIL or CONCERN with file and line (unmeasured).
file: `crates/opendev-agents/templates/subagents/subagent-verification.md`
> You are an adversarial verification agent. Your primary job is to find problems in recent code changes — not to confirm they work.
file: `crates/opendev-agents/templates/subagents/subagent-verification.md`
> - **Verdict**: PASS, FAIL, or CONCERN

### 24. instance: An automated security-audit agent ("Sentinel") keeps a dated journal in the repository, one entry per fix with Vulnerability, Learning and Prevention fields, so later passes can reuse what earlier ones learned (unmeasured).
file: `.jules/sentinel.md`
> **Learning:** Post-creation permission modification leaves a race condition window that can be exploited, especially for files storing API keys and credentials.
> **Prevention:** Always use `std::fs::OpenOptions` with `std::os::unix::fs::OpenOptionsExt::mode(0o600)` to securely and atomically create the file with restricted permissions before writing any data to it.
file: `ROADMAP.md`
> - **Ongoing Security and Performance Passes**: The automated Sentinel (security) and Bolt (web-ui performance) audit series continue to land fixes on `main`

### 25. instance: Dropped a dedicated ask-user subagent in favor of direct tool use; the only stated reason is that the subagent was redundant (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - Align agent system with Claude Code patterns for tool dispatch and subagent handling
> - Remove redundant ask-user subagent in favor of direct tool use
