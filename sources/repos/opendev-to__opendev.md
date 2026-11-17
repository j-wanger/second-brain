---
repo: opendev-to__opendev
url: https://github.com/opendev-to/opendev
commit: d32c660e4eed1a8e988d1fd58da88e41ba641d08
studied: 2026-11-16
files_read: [README.md, migration_docs/CONTEXT_ENGINEERING.md, docs/system-prompt-and-reminder-redesign.md, docs/subagent-execution-model.md, crates/opendev-context/src/compaction/levels.rs, crates/opendev-context/src/compaction/mod.rs, crates/opendev-context/src/compaction/compactor/stages.rs, crates/opendev-context/src/compaction/compactor/summary.rs, crates/opendev-context/src/compaction/artifacts.rs, crates/opendev-context/src/validated_list.rs, crates/opendev-agents/src/doom_loop.rs, crates/opendev-agents/templates/reminders.md, crates/opendev-agents/src/react_loop/loop_state.rs, crates/opendev-agents/src/attachments/mod.rs, crates/opendev-agents/src/attachments/collectors/todo_state.rs, crates/opendev-agents/templates/system/main/main-output-awareness.md, crates/opendev-agents/templates/system/main/main-reminders-note.md, crates/opendev-agents/templates/system/critique.md, crates/opendev-config/src/migration.rs]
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
