---
repo: kornysietsma__tool-gate-hook
url: https://github.com/kornysietsma/tool-gate-hook
commit: 56b9db4553e5eb1252ee36af0326e8d17627cb7e
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/review-findings.md, docs/configuration-guide.md, src/lib.rs, src/policy.rs, src/paths.rs, src/auditing.rs, examples/claude.toml]
---
A Rust PreToolUse hook for Claude Code and GitHub Copilot CLI that gates agent tool calls with TOML allow/deny/ask rules matched against the raw hook payload, and writes a JSONL audit log of every call.

## Items

### 1. technique: Every rule is evaluated; the strictest matching decision wins (deny > ask > allow) regardless of file order, and no match passes through to the agent's own permission flow.
file: `src/policy.rs`
> pub fn decided_by(&self) -> Option<&Rule> {
>         let decision = self.matches.iter().map(|rule| rule.decision).max()?;
file: `docs/configuration-guide.md`
> So a deny anywhere in the file beats any allow, and an `ask` forces a prompt even when an allow rule also matches. Use that to carve exceptions out of broad allows.

### 2. technique: Shell commands are not parsed; allow rules carry a `not_regex` shell-chaining pattern so a chained command makes the allow not match and falls through to the human prompt instead of being allowed.
file: `examples/claude.toml`
> # Use as `not_regex = "@shell_chain"` so an allow rule never matches a chained command.
> shell_chain = ';|\||`|&&|&[^0-9]|&$|\$\('
file: `docs/configuration-guide.md`
> - **Allow rules** can be fooled into matching more than you meant, which is why they should carry `not_regex = "@shell_chain"` and anchor with `^`. An over-broad allow is the dangerous mistake.

### 3. technique: The gate never fails silently open or locks the user out: a broken config turns every call into an `ask` carrying the error, a bad payload passes through with a warning, and the process always exits 0.
file: `src/lib.rs`
> /// Evaluates one hook payload. Never fails: errors become warnings plus a passthrough or an `ask`
file: `src/lib.rs`
> let reason = format!(
>                 "tool-gate-hook config error ({}): {e:#}",
>                 config_path.display()
>             );
>             Outcome {
>                 output: Some(agent.render(Decision::Ask, &reason)),
file: `docs/review-findings.md`
> | 6 | **Config errors fail open silently.** A missing or broken config makes `run` exit 1, so Claude proceeds through its normal flow and nothing visible tells you the hook is off. | by reading | Config error produces `ask` |

### 4. technique: Path containment for agent file writes canonicalises the longest existing prefix (following symlinks) before applying the not-yet-existing remainder textually, so symlinks and `..` cannot escape an allowed directory.
file: `src/paths.rs`
> /// The longest existing prefix is canonicalised first, so symlinks are followed before any
> /// `..` is applied (as the OS does); only the not-yet-existing remainder is cleaned up
> /// textually, and it cannot contain symlinks.
file: `docs/review-findings.md`
> - **Regex exclusions are a weak path-safety tool.** A `\.\.` exclusion is heuristic and ignores symlinks. The `under` matcher replaces it.

### 5. technique: The audit log records the raw payload, every matching rule and the deciding rule; long string values are cut to `max_value_len` (default 1024) with an explicit `…[truncated, N chars]` marker, keys and structure kept.
file: `src/auditing.rs`
> Value::String(format!("{kept}…[truncated, {len} chars]"))
file: `docs/configuration-guide.md`
> Optional. Leaving it out disables auditing. When present, `file` is required (its directory must already exist), `level` defaults to `matched` and `max_value_len` to `1024`.
file: `docs/review-findings.md`
> - **Audit records need to explain decisions.** The current record has only a free-text reason, with no rule identity, no list of other matching rules, no config path and no agent. Truncation cuts silently at 256 chars with no indication of the original length.

### 6. instance: Keep agent hook payloads as raw JSON values addressed by field path rather than fixed structs, because agents change what they send and fixed structs drop new fields (unmeasured).
file: `AGENTS.md`
> Keep the payload as a `serde_json::Value`: a fixed struct drops new fields and breaks when agents change what they send.

### 7. instance: Deny reasons should be written for the model to act on, not echo the matched command (unmeasured).
file: `docs/review-findings.md`
> - **Make reasons useful to the model.** The default reason echoes the full command (`Matched rule for Bash with command: …`), which tells the model nothing actionable. Per-rule `reason` text fixes this.

### 8. finding: On a real Copilot CLI install (checked 2026-10-04) the tool used to create files depended on the model: Haiku 4.5 used `create` with a path field, a GPT model used `apply_patch` with a plain patch string, so permission rules must cover both.
file: `README.md`
> Both agents have been checked on a real install (2026-10-04): payloads captured, and `allow`, `deny`, `ask` and config-error behaviour seen in the UI. Things to know about Copilot CLI:
>
> - Copilot picks its tools per model. Haiku 4.5 created files with `create` (`toolArgs.path`, `file_text`), while a GPT model used `apply_patch`, whose `toolArgs` is the patch text as a plain string: gate it with a regex on `toolArgs`, not a path. Write rules for both.
limits: one manual check on one install; GPT model version not named; some Copilot behaviours listed as not tested.
