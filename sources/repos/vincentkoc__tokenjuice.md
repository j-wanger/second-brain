---
repo: vincentkoc__tokenjuice
url: https://github.com/vincentkoc/tokenjuice
commit: 3d0e8aec707850670ee3c06bbe1284cc4d9a7792
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/spec.md, docs/rules.md, docs/verification-inventory.md, src/core/integrations/compact-bash-result.ts, src/core/integrations/rewrite-policy.ts, src/core/integrations/compact-framework-result.ts, src/core/classify.ts, src/core/reduce.ts, src/core/inventory-safety.ts, src/hosts/shared/hook-output.ts, src/rules/git/status.json]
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
