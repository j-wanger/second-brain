---
repo: Dicklesworthstone__destructive_command_guard
url: https://github.com/Dicklesworthstone/destructive_command_guard
commit: 519ccf8271342dc3cc55d61b295c208bb99cd06d
studied: 2026-11-16
files_read: [README.md, docs/graduated-response.md, docs/design-allow-once-short-code.md, docs/design-2cu-false-positive-reduction.md, docs/performance-issue-555.md, docs/planning/AGENT_FRIENDLINESS_REPORT.md, src/context.rs, src/hook.rs, src/heredoc.rs, src/config.rs, src/suggestions.rs, src/evaluator.rs]
---
A Rust pre-tool-use hook for many coding agents (Claude Code, Codex, Gemini CLI, Cursor and others) that inspects each shell command an agent is about to run and blocks destructive ones (git reset --hard, rm -rf, DROP TABLE, kubectl delete) with an explanation and safer alternatives.

## Items

### 1. technique: When a guard cannot finish inspecting a command, it answers "ask"; but if the hook payload declares an unattended permission mode (bypassPermissions, dontAsk), it switches to deny, since nobody is there to answer.
file: `src/hook.rs`
>     /// Whether the payload declares a permission mode in which no human is
>     /// guaranteed to answer a prompt (`bypassPermissions`, `dontAsk`).
>     ///
>     /// Claude Code documents that a hook `deny` blocks in every mode,
>     /// including `bypassPermissions`, but not what a hook `ask` does there.
>     /// dcg answers an unverified command (deadline or size exhausted) with
>     /// `ask` by default, which in these modes may be waved through for
>     /// exactly the command dcg declined to inspect, so such payloads get the
>     /// `unverified_decision = "deny"` posture automatically.
file: `README.md`
> dcg distinguishes an unreadable hook envelope from a command whose safety
> evaluation began but could not finish. It never treats elapsed analysis time or
> an oversized extracted command as proof that execution is safe.

### 2. idea: A command guard for agents must classify which parts of a command line are executed and which are data; ambiguity is treated as executed, accepting false positives over false negatives.
file: `src/context.rs`
> //! 1. **Ambiguous → Executed**: If classification is uncertain, treat as executable
> //! 2. **False positives over false negatives**: Better to block safe commands than allow dangerous ones
> //! 3. **Performance**: Classification adds <100μs to typical commands

### 3. technique: Span classifier: single-quoted strings are Data and skipped; arguments after -c/-e of interpreters are InlineCode and always checked; heredoc bodies escalate to deeper analysis; unknown spans get the executed treatment.
file: `src/context.rs`
>     /// Content of -c/-e flags (bash -c, python -c, node -e).
>     /// Pattern matching MUST be applied - this is code!
>     InlineCode,
> 
>     /// Single-quoted string - no variable substitution possible.
>     /// Pattern matching can be SKIPPED (safe to ignore).
>     Data,
> 
>     /// Heredoc body - escalate to Tier 2/3 analysis.
>     /// Pattern matching should be applied with heredoc-aware logic.
>     HeredocBody,
> 
>     /// Ambiguous context - conservative treatment as Executed.
>     /// Pattern matching MUST be applied.
>     Unknown,

### 4. technique: Embedded scripts (heredocs, python -c, bash -c) are checked in three tiers: regex trigger, bounded extraction (1MB, 10,000 lines, 10 heredocs, 50ms), then AST matching; inner shell is re-evaluated recursively; extraction failure runs a fallback regex scan.
file: `src/heredoc.rs`
> impl Default for ExtractionLimits {
>     fn default() -> Self {
>         Self {
>             max_body_bytes: 1024 * 1024, // 1MB
>             max_body_lines: 10_000,
>             max_heredocs: 10,
>             timeout_ms: 50,
>         }
>     }
> }
file: `README.md`
> - Maximum body size (default: 1MB)
> - Maximum lines (default: 10,000)
> - Maximum heredocs per command (default: 10)
> - Timeout (default: 50ms)
file: `README.md`
> When extracted content is itself a shell script (e.g., `bash -c "git reset --hard"`), Tier 3 recursively extracts inner commands and re-evaluates them through the full pipeline:

### 5. technique: Broad policy relaxations (warn/log for a whole pack or default mode) are silently raised back to deny for critical-severity rules; only a per-rule override can relax a critical rule.
file: `src/config.rs`
> /// Critical rules may use deny or the still-blocking ask mode from broad
> /// policy. Warn/log remain available only through an explicit per-rule
> /// override, preserving the existing safeguard against accidental global
> /// relaxation.

### 6. technique: A denial carries typed suggestions (safer alternative, workflow fix, documentation) each with a concrete command, so the agent gets a next step instead of a bare refusal.
file: `src/suggestions.rs`
>             Suggestion::new(
>                 SuggestionKind::SaferAlternative,
>                 "Use `git reset --soft` or `--mixed` to preserve changes",
>             )
>             .with_command("git reset --soft HEAD~1"),
>             Suggestion::new(
>                 SuggestionKind::WorkflowFix,
>                 "Consider using `git stash` to save changes temporarily",
>             )
>             .with_command("git stash"),

### 7. instance: Escape hatch for false positives scoped tightly: each block prints a short code; a human grants a time-limited, by default single-use exception tied to the exact command and cwd. (unmeasured)
file: `docs/design-allow-once-short-code.md`
> - Provides a time-limited escape hatch for false positives.
> - Preserves safety guarantees (scoped to exact command + cwd).
> - Is auditable, deterministic, and safe under concurrent hook execution.

### 8. finding: Removing repeated analysis in the hook cut the fresh-process median latency for a 300-line Python heredoc from 108.3 to 65.4 ms (history disabled) and 97.7 to 55.7 ms (small history DB); the report that motivated it saw ~84 ms for `ls -la` and 563 ms for 300-line heredocs.
file: `docs/performance-issue-555.md`
> Paired fresh-process measurements of the first integrated stage reduced the
> 300-line Python median from 108.3 to 65.4 ms with history disabled and from
> 97.7 to 55.7 ms with a small history database. Large quoted-data and
> commit-message cases also used substantially less CPU. This document records
> the measured binaries, raw observations, phase attribution, security checks,
> and the remaining storage and tail-latency limits.
file: `docs/performance-issue-555.md`
> reports fresh-process Claude Code `PreToolUse` hook latency in DCG 0.15.3. On the
> reporter's loaded eight-core Linux host, median wall times were approximately
> 84 ms for `ls -la`, 274 ms for a 40-line Python heredoc, 563 ms for a 300-line
> Python heredoc, and 146 ms for a compound command. The reported history contained
> 247,625 commands over 30 days, with roughly 1.0-second p95, 2.2-second p99, and a
> 5-second maximum. Those observations motivate the investigation; they are not
> universal timings or a controlled attribution to AST analysis or history I/O.
limits: first integrated stage only; reporter's numbers from one loaded eight-core Linux host and "not universal timings or a controlled attribution"; storage and tail-latency limits remain.
