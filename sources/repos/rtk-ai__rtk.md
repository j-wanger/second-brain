---
repo: rtk-ai__rtk
url: https://github.com/rtk-ai/rtk
commit: 63b8c3e26ec9487eb3953a142a8279366b5f5689
studied: 2026-11-16
files_read: [README.md, CONTRIBUTING.md, src/filters/README.md, src/hooks/README.md, src/discover/README.md, src/learn/README.md, src/learn/detector.rs, src/core/guard.rs, src/core/tee.rs, src/core/retriever.rs, src/hooks/trust.rs, hooks/rtk-awareness.md, docs/guide/resources/savings-explained.md, docs/guide/proxy/compression.md, proxy/src/lib.rs, proxy/src/pipeline/ccr/mod.rs, proxy/src/pipeline/ccr/anthropic.rs, engine/src/pipeline/validate.rs, engine/src/registry.rs, engine/src/method.rs, docs/usage/FEATURES.md, docs/usage/TRACKING.md]
---
RTK is a Rust CLI that sits between a coding agent and the shell (via PreToolUse command-rewriting hooks) and compresses command output before it enters the agent's context; an optional local proxy also compresses tool results in API traffic.

## Items

### 1. technique: never-worse guard: if the filtered output's estimated tokens exceed the raw output's, emit the raw output instead
file: `src/core/guard.rs`
> /// Returns `filtered`, or `raw` when `filtered` would emit more tokens.
> pub fn never_worse<'a>(raw: &'a str, filtered: &'a str) -> &'a str {
>     if estimate_tokens(filtered) > estimate_tokens(raw) {
>         raw
>     } else {
>         filtered
>     }
> }
file: `CONTRIBUTING.md`
> Enforce it with `guard::never_worse(raw, filtered)` — print and track the value it returns (use `runner::emit_guarded(filtered, hint, raw)` when appending a tee hint). It guarantees RTK never emits more tokens than the raw command, down to emitting nothing when the command produced nothing.

### 2. technique: on a failed command with raw output of at least 500 bytes, store the full output in a content-addressed sqlite store and append a one-line recall hint to the compressed output
file: `src/core/retriever.rs`
> pub const MIN_FAILURE_BYTES: usize = 500;
file: `src/core/tee.rs`
>         RecoveryMode::Sqlite => {
>             if exit_code == 0 {
>                 return None;
>             }
>             store_hint(cfg, raw, command_slug, Some(exit_code))
>         }
file: `src/core/tee.rs`
>         Stored::Saved(s) => Some(format!("[full output: rtk recall {}]", s.hash)),

### 3. technique: reversible compression (CCR): oversized tool results become head+tail preview plus a content-hash marker; originals cached; an injected retrieve tool, resolved by the proxy itself, returns them on demand
file: `proxy/src/pipeline/ccr/mod.rs`
> //!   1. **Compress** — on the request, each oversized tool-output text block
> //!      is replaced by a short head+tail preview plus a marker naming a
> //!      content-hash `id`. Pure function of the block's own content, so the
> //!      prefix the provider sees stays byte-stable across turns.
> //!   2. **Cache** — the original full content is stored in ICM under a
> //!      session-scoped topic (`ccr/{session}/{id}`). A distinct `ccr/`
> //!      prefix keeps it out of keyword recall.
> //!   3. **Retrieve** — an `rtk_retrieve` tool is injected into the request.
> //!      When the model calls it, the proxy resolves it itself from the
> //!      cache (see `crate::ccr_forward`) and never surfaces the tool to the
> //!      client.
file: `proxy/src/pipeline/ccr/anthropic.rs`
>         "description": "Retrieve the full content of a block that rtk-proxy compressed. \
>                         Pass the id from the [rtk-proxy: compressed …] marker; optional \
>                         `query` to get only the relevant part. IMPORTANT: call this tool \
>                         ALONE — never in parallel with any other tool call.",
file: `docs/guide/proxy/compression.md`
> Name the rule `ccr`: its `tokens_gt` is the floor below which a result is left alone (1500 tokens if the rule has none). `Read` results are never compressed. `RTK_PROXY_CCR=false` keeps the method off even when a rule names it.

### 4. idea: any rewrite applied to blocks already in the conversation must be a pure, deterministic function of the block, or it changes the cached prefix and the whole prefix is re-billed
file: `docs/guide/proxy/compression.md`
> A block already in the conversation is part of the provider's cached prefix. If RTK treated it differently on one turn than on the previous one, the whole prefix would be re-billed. So a proxy rule may only use **cache-stable** methods and conditions that are identical on every turn (error E010 otherwise).

### 5. technique: compression methods declare cache_stable/deterministic/recovery metadata; a validator rejects non-cache-stable methods at the proxy site (E010)
file: `engine/src/pipeline/validate.rs`
>         if position.site == SiteKind::Proxy && !info.cache_stable {
>             push(Diagnostic::new(
>                 Code::E010,
>                 format!("method `{name}` is not cache-stable and cannot run under `proxy.request`"),
>             ));
>         }
file: `engine/src/registry.rs`
> pub fn safe_without_recall(method: &dyn Method) -> bool {
>     let info = method.info();
>     info.cache_stable && info.deterministic && info.recovery != Recovery::Recall
> }

### 6. instance: compressed output must stay a valid subset in the original tool's format, respect explicitly requested verbose flags, fail open to raw output, and cap only with a recovery hint (unmeasured)
file: `CONTRIBUTING.md`
> Filters should be flag-aware: default output (no flags) gets aggressively compressed, but verbose/detailed flags should pass through more content. When in doubt, preserve correctness.
file: `CONTRIBUTING.md`
> Don't invent new output formats. Don't add RTK-specific headers or markers in the default output. The filtered output should be indistinguishable from "a shorter version of the real command."
file: `CONTRIBUTING.md`
> Every filter needs a fallback path. Every hook must handle malformed input gracefully. Truncation follows the same rule: capping output at N items is only acceptable if accompanied by a hint that lets the agent recover the hidden data.

### 7. technique: mine session history for fail-then-corrected command pairs (correction within 3 following commands, confidence at least 0.6) and write them as an agent rules file
file: `src/learn/detector.rs`
> const CORRECTION_WINDOW: usize = 3;
> const MIN_CONFIDENCE: f64 = 0.6;
file: `src/learn/detector.rs`
>             // Boost confidence if correction succeeded
>             if !is_command_error(candidate.is_error, &candidate.output) {
>                 confidence = (confidence + 0.2).min(1.0);
>             }
file: `src/learn/README.md`
> Analyzes Claude Code session history to detect recurring CLI mistakes — commands that fail then get corrected by the agent. Powers the `rtk learn` command, which identifies error patterns (unknown flags, wrong paths, missing args) and can auto-generate `.claude/rules/cli-corrections.md` to prevent them.

### 8. technique: user-supplied output filters (which can hide what the agent sees) run only after explicit trust, recorded as a SHA-256 of file contents; any edit invalidates trust
file: `src/hooks/trust.rs`
>     let actual_hash = integrity::compute_hash_bytes(&bytes);
> 
>     if actual_hash == entry.sha256 {
file: `src/filters/README.md`
> Because a filter can rewrite or hide the command output an agent sees, **custom filter files are not applied until you trust them**.

### 9. instance: a short awareness prompt tells the agent output is condensed, to treat it as complete, and when to bypass compression (unmeasured)
file: `hooks/rtk-awareness.md`
> Command output here is condensed to save tokens, keeping every signal and
> dropping costly noise. Treat it as the complete result: run commands
> normally, and batch related commands into one call to avoid extra turns.
> Truncated results state their recovery path in their own output. Re-run a
> command as `rtk bypass <cmd>` only when its result is unusable: empty when
> output was clearly expected, contradicting its exit code, or garbled.

### 10. idea: tool-output reduction dilutes into cost: it is one part of input tokens, which are one part of the bill, so report the output byte ratio, not a cost saving
file: `docs/guide/resources/savings-explained.md`
> So the reduction dilutes at every step: a large cut in bash output produces a smaller cut in input tokens, and a smaller one again in cost. A command showing 90% fewer output bytes does not make your session 90% cheaper.
file: `docs/guide/resources/savings-explained.md`
> - **The percentage is reliable.** The same estimator is applied to the raw output and the filtered output, so the ratio between them holds regardless of the estimator's absolute accuracy.
