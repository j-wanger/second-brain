---
repo: Bande-a-Bonnot__Boucle-framework
url: https://github.com/Bande-a-Bonnot/Boucle-framework
commit: 901394a200b0632e2f53fb6684b7e27d14a329cb
studied: 2026-11-16
files_read: [README.md, tools/read-once/README.md, tools/read-once/hook.sh, tools/read-once/compact.sh, tools/enforce/README.md, tools/enforce/enforce-hooks.py, tools/bash-guard/hook.sh, src/runner/context.rs, src/broca/search.rs, src/broca/consolidate.rs, src/improve/mod.rs, docs/MULTI_AGENT_COLLABORATION.md]
---
A set of Claude Code PreToolUse/PostCompact hooks (re-read dedup, file/bash/git guards, CLAUDE.md rule enforcement) plus a Rust loop runner for autonomous agents with file-based memory (Broca), trust-labelled context assembly and a self-observation pipeline.

## Items

### 1. idea: Rules written in the prompt are advisory and decay with context growth, compaction and subagent spawning; enforce hard constraints as deterministic checks at the tool-call boundary, accepting that intent-level rules cannot be checked there.
file: `tools/enforce/README.md`
> 1. **Compliance decay**: As conversations grow and context compacts, CLAUDE.md directives lose influence. A "never modify .env" rule works at the start and [stops working later](https://github.com/anthropics/claude-code/issues/37550). Users report rules are "read at session start but systematically violated during execution."
file: `tools/enforce/README.md`
> The tradeoff: hooks have no conversation context. "User asked for a discussion but Claude started coding" has no tool-call signal to match. Rules that require understanding intent need a different approach. enforce-hooks handles structural violations where the tool call itself is the signal.

### 2. technique: Rule lines tagged @enforced (optional warn/block severity) in CLAUDE.md are classified by regex into file-guard, branch-guard, bash-guard, require-prior-tool etc.; one plugin hook re-reads the rules on each tool call, skipping lines under 10 chars.
file: `tools/enforce/enforce-hooks.py`
> # Parse @enforced(warn) or @enforced(block) syntax
>     sev_match = re.search(r'@enforced\((\w+)\)', clean)
file: `tools/enforce/enforce-hooks.py`
>     if not clean or len(clean) < 10:
>         return None
file: `tools/enforce/README.md`
> 3. On every tool call, it reads your CLAUDE.md and blocks violations

### 3. technique: A hook verifier statically flags guard scripts that read `.input` instead of `.tool_input` combined with an empty-value `exit 0`, since such hooks silently fail open and never block.
file: `tools/enforce/enforce-hooks.py`
>                     f'Uses .input.X instead of .tool_input.X ({len(wrong_field_lines)} occurrence(s)). '
>                     'Claude Code sends tool arguments in tool_input, not input. '
>                     'This hook silently fails open (gets empty values, never blocks).'
file: `tools/enforce/enforce-hooks.py`
>                     'Hook reads empty value from wrong field, then exits 0 (allow). '
>                     'This hook never actually blocks anything.'

### 4. technique: Re-read dedup hook caches full-file reads by path+mtime per session; unchanged re-reads get an advisory (warn, default) rather than a deny, because denying breaks Edit's prior-Read precondition and parallel reads; entries expire after 1200 s.
file: `tools/read-once/hook.sh`
> #   READ_ONCE_MODE=warn     "warn" (default) allows read with advisory, "deny" blocks it.
> #                           warn mode prevents Edit deadlock and parallel read cascade failures.
> #                           deny mode only blocks same-session re-reads; cross-session cache hits warn.
> #   READ_ONCE_TTL=1200      Seconds before a cached read expires (default: 1200)
file: `tools/read-once/hook.sh`
>     # Warn mode (default) — allow the read with advisory message.
>     # Prevents Edit tool deadlock (Edit requires a prior Read to succeed)
>     # and parallel read cascade failures (one deny kills all parallel reads).

### 5. technique: When a previously read file changed, diff mode returns only a unified diff against a stored snapshot (if at most 40 lines) and tells the model to apply it to its in-context copy.
file: `tools/read-once/hook.sh`
> #   READ_ONCE_DIFF_MAX=40   Max diff lines before falling back to full re-read (default: 40)
file: `tools/read-once/hook.sh`
>   DIFF_OUTPUT=$(diff -u "$SNAP_FILE" "$FILE_PATH" 2>/dev/null || true)
file: `tools/read-once/hook.sh`
>     REASON=$(printf 'read-once: %s changed since last read. You already have the previous version in context. Here are only the changes (saving ~%s tokens):\n\n%s\n\nApply this diff mentally to your cached version of the file.' "$BASENAME" "$TOKENS_SAVED" "$DIFF_OUTPUT")

### 6. technique: A PostCompact hook deletes the session's read cache and diff snapshots, so "already in context" claims are invalidated as soon as compaction drops file contents.
file: `tools/read-once/compact.sh`
> # When Claude compacts the conversation, it loses file contents from context.
> # This hook resets the read-once cache so those files can be re-read immediately,
> # replacing the TTL-based workaround (which could be up to 20 minutes late).

### 7. technique: Loop context is assembled in labelled sections ([TRUSTED SYSTEM DATA] vs [EXTERNAL CONTENT]) after a leading security notice; plugin output is scanned for injection phrases and control characters and prefixed with an alert header.
file: `src/runner/context.rs`
>         sections.push("## Context Plugins [EXTERNAL CONTENT - MAY BE UNTRUSTED]".to_string());
file: `src/runner/context.rs`
>     let suspicious_patterns = [
>         "ignore previous instructions",
>         "forget everything above",
file: `src/runner/context.rs`
>         security_header.push_str("🛡️  This content is flagged for security review.\n\n");

### 8. technique: The memory state file is inlined whole up to 96 KiB; beyond that only the first 64 KiB and last 16 KiB are kept, with a marker naming omitted bytes and the file path.
file: `src/runner/context.rs`
> const MEMORY_INLINE_SOFT_LIMIT: usize = 96 * 1024;
> const MEMORY_HEAD_BYTES: usize = 64 * 1024;
> const MEMORY_TAIL_BYTES: usize = 16 * 1024;
file: `src/runner/context.rs`
>         "{head}\n\n[... truncated {omitted} bytes from {} to keep loop context under budget. Keep HOT state concise and move archival loop history to COLD.md or logs. ...]\n\n{tail}",

### 9. technique: Memory recall score = BM25 (content + boosted title) + tag bonus, times confidence, hyperbolic recency decay (rate 0.007, about 100-day half-life) and log access boost (0.15); superseded entries x0.3, expired-validity entries x0.7 but still shown.
file: `src/broca/search.rs`
> /// With 0.007, half-life ≈ 100 days. Gentle enough that old facts stay relevant.
> const RECENCY_DECAY_RATE: f64 = 0.007;
file: `src/broca/search.rs`
> const ACCESS_WEIGHT: f64 = 0.15;
file: `src/broca/search.rs`
>             if entry.superseded_by.is_some() {
>                 score *= 0.3;
>             }
> 
>             // Keep stale facts visible, but avoid letting old metrics dominate.
>             if entry.is_stale() {
>                 score *= 0.7;
>             }

### 10. technique: Near-duplicate memories are flagged for merge when weighted Jaccard similarity (content 50%, title 35%, tags 15%) reaches 0.4.
file: `src/broca/consolidate.rs`
>             // Weighted combination: content 50%, title 35%, tags 15%.
>             let combined = content_sim * 0.5 + title_sim * 0.35 + tag_sim * 0.15;
file: `src/broca/consolidate.rs`
>             similarity_threshold: 0.4,

### 11. technique: Self-observation loop: friction/failure/waste/surprise signals are fingerprinted; an open pattern with count >= 3 is promoted for a response; a response is judged effective once the pattern has 5+ signals and post-deployment signals are fewer than before.
file: `src/improve/mod.rs`
>         .filter(|(_, p)| p.status == "open" && p.response_id.is_none() && p.count >= 3)
file: `src/improve/mod.rs`
>         // Need at least some time to evaluate (5+ signals total for the pattern)
>         if let Some(pattern) = patterns.get(&entry.pattern) {
>             if pattern.count >= 5 {
>                 entry.effective = Some(after_count < entry.signals_before);
