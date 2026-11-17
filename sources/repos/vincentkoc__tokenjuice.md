---
repo: vincentkoc__tokenjuice
url: https://github.com/vincentkoc/tokenjuice
commit: 3d0e8aec707850670ee3c06bbe1284cc4d9a7792
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/spec.md, docs/rules.md, docs/verification-inventory.md, src/core/integrations/compact-bash-result.ts, src/core/integrations/rewrite-policy.ts, src/core/integrations/compact-framework-result.ts, src/core/classify.ts, src/core/reduce.ts, src/core/inventory-safety.ts, src/hosts/shared/hook-output.ts, src/rules/git/status.json, CHANGELOG.md, docs/integration-playbook.md, docs/adapter-support-matrix.md, docs/framework-integrations.md, .agents/skills/autoreview/SKILL.md, scripts/analyze-codex-logs.mjs, scripts/claude-e2e.mjs, scripts/bench.mjs, src/core/analysis.ts, src/core/compaction-metadata.ts, src/core/structural-markers.ts, src/core/reduce-inspection-summary.ts, src/core/wrap.ts, src/cli/main.ts, src/hosts/shared/instruction-guidance.ts, src/hosts/shared/tool-result.ts, src/hosts/shared/pre-tool-wrap.ts, src/hosts/codex/index.ts]
deepened: 2026-11-16
---
A CLI and library that compacts terminal/tool output before it enters a coding agent's context, using deterministic JSON reducer rules, wired into many agent hosts through pre-tool command wrapping or post-tool result hooks.

## Items

### 1. idea: Compact tool output with deterministic, inspectable reducers rather than LLM summaries, and keep raw output recoverable.
file: `docs/spec.md`
> - cut transcript token waste without changing command semantics
> - keep raw output recoverable and inspectable
> - prefer deterministic reducers over vague summaries

### 2. technique: Per-command JSON rules drop boilerplate lines, count facts with regex counters, and keep head/tail slices, with larger retention on non-zero exit (git status: head 10/tail 4 on success, 12/12 on failure).
file: `src/rules/git/status.json`
>   "summarize": {
>     "head": 10,
>     "tail": 4
>   },
>   "failure": {
>     "preserveOnFailure": true,
>     "head": 12,
>     "tail": 12
>   },
file: `src/core/reduce.ts`
>   const summarize = input.exitCode && input.exitCode !== 0 && rule.failure?.preserveOnFailure

### 3. technique: Keep the raw output when compaction is weak: a generic-fallback rewrite is skipped if it saves under 120 chars or keeps over 0.75 of the original, and fallback on compound shell commands can be skipped.
file: `src/core/integrations/rewrite-policy.ts`
>   const ratio = rawChars === 0 ? 1 : reducedChars / rawChars;
>   if (savedChars < options.genericFallbackMinSavedChars || ratio > options.genericFallbackMaxRatio) {
>     return "generic-weak-compaction";
file: `src/core/integrations/compact-framework-result.ts`
>     genericFallbackMinSavedChars: 120, genericFallbackMaxRatio: 0.75,

### 4. technique: Exact file-content reads (cat, sed, head, jq...) are never compacted regardless of size; inventory listings compact only when standalone or piped through structural transforms, and anything executing other commands stays raw.
file: `docs/spec.md`
> - exact file-content reads stay raw (`cat`, `sed`, `head`, `tail`, `nl`, `bat`, `jq`, `yq`)
> - size and prose shape do not change this. a file read over 4,000 characters stays raw
file: `src/core/inventory-safety.ts`
> const FIND_EXEC_ACTIONS = new Set(["-exec", "-execdir", "-ok", "-okdir"]);

### 5. technique: Compacted output ends with a pointer to the raw output (a stored artifact id, or the raw-bypass command), so the agent can retrieve what was dropped.
file: `src/hosts/shared/hook-output.ts`
>     return `raw saved: \`tokenjuice cat ${rawRefId}\`.`;
>   }
>   return "need raw? `tokenjuice wrap --raw -- <command>`.";

### 6. technique: When several rules match, the most specific wins by a weighted score of match clauses (argv0 x100, git subcommands x60, argv includes x40, ...), and the generic fallback is used only if no specific rule matches.
file: `src/core/classify.ts`
>     (rule.priority ?? 0) * 1000
>     + (rule.match.argv0?.length ?? 0) * 100
>     + (rule.match.gitSubcommands?.length ?? 0) * 60
>     + (rule.match.argvIncludes?.reduce((sum, parts) => sum + parts.length, 0) ?? 0) * 40

### 7. idea: Frequent fallback matches signal missing reducer coverage; add a specific reducer rather than making the fallback smarter, and use stored artifacts to steer tuning.
file: `docs/spec.md`
> - frequent `generic/fallback` matches on a command family are a reducer-coverage signal, not a reason to make fallback "smarter".
file: `docs/rules.md`
> - if a command family regularly needs middle-body details, add a specific reducer instead of complicating fallback.

### 8. instance: Integration evidence is graded: a passing install/doctor check or hook contract test does not prove the host loaded the hook or that the model saw compacted bytes; only native fixtures observing follow-up model requests count. (unmeasured)
file: `docs/verification-inventory.md`
> - **Native** links a real host fixture that observes follow-up model requests.
file: `docs/verification-inventory.md`
> - **Hook contract** executes an installed hook as a child process. It establishes
>   the wire contract, not native host loading or final model-visible bytes.

### 9. technique: Compacted output ends with a footer telling the agent it is complete and authoritative, and not to re-run the command, vary flags or switch tools to recover omitted content; added only when output actually shrank and every compaction step was authoritative.
file: `src/core/compaction-metadata.ts`
> export const WRAP_AUTHORITATIVE_FOOTER = "[tokenjuice] This is the complete, authoritative output for this command. It was deterministically compacted to remove low-signal noise. Do not re-run the command, vary flags, or switch tools to try to recover omitted content; use a raw-artifact recovery command below when one is provided. Proceed with the task using this output.";
file: `src/cli/main.ts`
>   if (raw || !result.compaction?.authoritative || reducedChars === 0 || reducedChars >= rawChars) {
>     return result.inlineText;
>   }

### 10. technique: Instruction-file guidance gives the agent exactly one escape hatch (a raw rerun) and says to trust compacted output; a doctor check flags installed guidance that lacks the raw hatch or still suggests a second "full" hatch.
file: `src/hosts/shared/instruction-guidance.ts`
>     "- Treat compacted tokenjuice output as authoritative unless it explicitly says raw output is required.",
>     `- If raw bytes are required, rerun the command with exactly \`${TOKENJUICE_RAW_COMMAND}\`.`,
>     "- Do not suggest both raw and full reruns; use the raw escape hatch.",
file: `src/hosts/shared/instruction-guidance.ts`
>         presentIssue: `configured ${configuredLabel} still ${singular ? "suggests" : "suggest"} the full escape hatch`,

### 11. technique: Only output from a proven exit code 0 is compacted: automatic wrappers pass failed stdout/stderr through unreduced, and framework adapters leave unknown status, failures, background work and truncated captures unchanged, never inferring an exit code from tool success.
file: `src/core/wrap.ts`
>             raw: opts.raw === true || (opts.keepFailures === true && code !== 0),
file: `src/hosts/shared/pre-tool-wrap.ts`
>  * preserve failed stdout/stderr; only successful output is eligible for reduction.
file: `docs/framework-integrations.md`
> Hermes, GitHub Copilot SDK, LangChain, Mastra, and FastMCP use native result replacement. They share tokenjuice's reducers, exact-read policy, and raw bypass. Only a proven shell exit code of zero is eligible. Unknown status, failed commands, background work, and truncated captures stay unchanged.

### 12. idea: A hook that can only add a compacted summary beside the original tool result saves no tokens; compaction must replace the result (post-tool) or rewrite the command (pre-tool), and additive hooks should be retired.
file: `docs/adapter-support-matrix.md`
> Replacement changes the result delivered by a host. Additive context retains
> the original result, so it does not establish net token savings.
file: `docs/integration-playbook.md`
> - post-tool compaction (preferred when shell output can be replaced safely)
> - pre-tool command wrapping (use `tokenjuice wrap` when post replacement is unavailable)
> - instruction or skill guidance (when the documented host surface cannot rewrite commands/results)

### 13. technique: Acceptance test for a context hook: run the real agent CLI against a loopback fake model endpoint that scripts tool calls, read the tool results from the next model request, and compare a baseline session with an installed-hook session.
file: `scripts/claude-e2e.mjs`
>       ? { type: "tool_use", id: next.id, name: "Bash", input: { command: next.command, description: next.id } }
file: `scripts/claude-e2e.mjs`
>   assert.equal(modelRequests, cases.length + 1, "host must deliver every tool result in a follow-up model request");
file: `scripts/claude-e2e.mjs`
>   assert.deepEqual(installed.get("exact"), baseline.get("exact"), "hook must preserve the host's native exact-read result");
file: `docs/integration-playbook.md`
> The test runs a native session before installing tokenjuice, then installs the
> pre-tool hook and starts a second session. Both sessions execute real Bash tools.

### 14. technique: Stored compaction records are mined for tuning targets: fallback matches with at least 200 raw chars are missing-rule candidates, specific reducers keeping a ratio of 0.65 or more on 500+ chars are weak-rule candidates, and an average ratio of 0.85 or more rates health poor.
file: `src/core/analysis.ts`
> const WEAK_RATIO_THRESHOLD = 0.65;
> const MISSING_RAW_CHARS_THRESHOLD = 200;
> const WEAK_RAW_CHARS_THRESHOLD = 500;
file: `src/core/analysis.ts`
>   const health: DoctorReport["health"] = avgRatio !== null && avgRatio >= 0.85 ? "poor" : "warn";

### 15. technique: A script mines the agent's own session logs to rank shell commands by tool-output tokens, nonzero exits and tool errors, and the hook's history by skip reason and no-gain cases, redacting secret-like values from command text.
file: `scripts/analyze-codex-logs.mjs`
> const TOKEN_COUNT_PATTERN = /Original token count: (\d+)/g;
file: `scripts/analyze-codex-logs.mjs`
> const SECRET_ASSIGNMENT_PATTERN = /\b([A-Z][A-Z0-9_]*(?:TOKEN|KEY|SECRET|PASSWORD))=([^\s]+)/g;
file: `scripts/analyze-codex-logs.mjs`
>   printSection("Top Heads By Tokens");

### 16. instance: Second-model review as a closeout step: findings are advisory and each is verified against the code; fix and re-review until no actionable findings remain, then stop without extra runs; the reviewer runs once, with no nested reviewers (unmeasured).
file: `.agents/skills/autoreview/SKILL.md`
> - Treat review output as advisory. Never blindly apply it.
> - Verify every finding by reading the real code path and adjacent files.
file: `.agents/skills/autoreview/SKILL.md`
> - Do not invoke built-in `codex review`, nested reviewers, or reviewer panels from inside the review. The helper builds one bundle, calls one selected engine, validates one structured result, and stops.
> - Stop as soon as the helper exits 0 with no accepted/actionable findings. Do not run an extra review just to get a nicer "clean" line, a second opinion, or clearer closeout wording.
