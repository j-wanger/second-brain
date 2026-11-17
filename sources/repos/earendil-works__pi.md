---
repo: earendil-works__pi
url: https://github.com/earendil-works/pi
commit: a57438e918350a2387d7518e46c74f367cc7feaf
studied: 2026-11-16
files_read: [README.md, AGENTS.md, packages/coding-agent/docs/how-pi-works.md, packages/coding-agent/docs/compaction.md, packages/coding-agent/docs/codemode.md, packages/coding-agent/docs/skills.md, packages/coding-agent/docs/security.md, packages/coding-agent/docs/settings.md, packages/coding-agent/src/core/compaction/compaction.ts, packages/coding-agent/src/core/compaction/utils.ts, packages/coding-agent/src/core/tools/truncate.ts, packages/coding-agent/src/core/tools/bash.ts, packages/coding-agent/src/core/skills.ts, packages/coding-agent/src/core/system-prompt.ts, packages/coding-agent/src/core/mcp-servers.ts, packages/coding-agent/src/core/cache-warmer.ts, packages/coding-agent/src/core/output-guard.ts, packages/coding-agent/src/extensions/codemode/execute.ts, packages/coding-agent/examples/extensions/subagent/README.md, packages/evals/README.md, packages/evals/src/plan.ts, packages/evals/src/report.ts, apps/p2/docs/history-tool.md, apps/p2/plugins/history/tools.ts]
---
Pi is a minimal, extensible coding-agent harness (TypeScript monorepo: multi-provider LLM API, agent loop, terminal UI, SDK/RPC, a sandboxed "codemode" tool, and a paired-arm documentation eval runner).

## Items

### 1. technique: Auto-compaction fires when context tokens exceed window minus a 16384-token reserve; it walks back from the newest entry keeping about 20000 tokens, never cutting at a tool result, and appends a summary entry while originals stay stored.
file: `packages/coding-agent/src/core/compaction/compaction.ts`
> export function shouldCompact(contextTokens: number, contextWindow: number, settings: CompactionSettings): boolean {
> 	if (!settings.enabled) return false;
> 	return contextTokens > contextWindow - settings.reserveTokens;
> }
file: `packages/coding-agent/docs/compaction.md`
> By default, `reserveTokens` is 16384 tokens
file: `packages/coding-agent/docs/compaction.md`
> 1. **Find cut point**: Walk backwards through the finalized session projection, accumulating token estimates until `keepRecentTokens` (default 20k, configurable in `~/.pi/agent/settings.json` or `<project-dir>/.pi/settings.json`) is reached
file: `packages/coding-agent/src/core/compaction/compaction.ts`
> 	keepRecentTokens: 20000,
file: `packages/coding-agent/docs/compaction.md`
> Never cut at tool results (they must stay with their tool call).
file: `packages/coding-agent/docs/how-pi-works.md`
> Model context is reconstructed from the active branch. Compaction inserts a summary entry that replaces older messages in subsequent model requests. The original entries remain in the session tree.

### 2. technique: Before summarizing, the transcript is flattened into tagged text so the summarizer does not continue the conversation; tool results are cut to 2000 characters, thinking is dropped, and prompt-cache writes are disabled for the one-off request.
file: `packages/coding-agent/src/core/compaction/utils.ts`
> const TOOL_RESULT_MAX_CHARS = 2000;
file: `packages/coding-agent/src/core/compaction/utils.ts`
> /**
>  * Serialize LLM messages to text for summarization.
>  * This prevents the model from treating it as a conversation to continue.
file: `packages/coding-agent/src/core/compaction/utils.ts`
>  * Thinking is omitted. Providers return summaries of the real reasoning, and
>  * replayed thinking is often not part of the model's live context: for example,
>  * a block that does not match its request is dropped. Including it can make the
>  * summarization request larger than the context it summarizes.
file: `packages/coding-agent/src/core/compaction/compaction.ts`
> 	// Avoid cache writes for one-off summaries. Reuse caller-supplied routing when available;
file: `packages/coding-agent/src/core/compaction/utils.ts`
> Do NOT continue the conversation. Do NOT respond to any questions in the conversation. ONLY output the structured summary.

### 3. technique: Compaction and branch summaries carry cumulative read-files and modified-files lists extracted from tool calls, so file awareness survives repeated summarization.
file: `packages/coding-agent/docs/compaction.md`
> Default compaction and branch summarization track files cumulatively. Both extract file operations from tool calls in the messages being summarized. Compaction also carries file lists from the previous Pi-generated compaction.

### 4. technique: Tool output is truncated at 2000 lines or 50KB, whichever hits first, and the truncated result names the path of a file holding the full output.
file: `packages/coding-agent/src/core/tools/truncate.ts`
> export const DEFAULT_MAX_LINES = 2000;
> export const DEFAULT_MAX_BYTES = 50 * 1024; // 50KB
file: `packages/coding-agent/src/core/tools/bash.ts`
> text += `\n\n[Showing lines ${startLine}-${endLine} of ${truncation.totalLines}. Full output: ${snapshot.fullOutputPath}]`;

### 5. technique: Codemode: the model writes a JavaScript script run in a QuickJS sandbox that calls the other tools; only script output (default 10000-token budget) reaches the model, inline tool declarations share a 3000-token budget, and the rest are found by search.
file: `packages/coding-agent/docs/codemode.md`
> The `codemode` tool lets the model write a JavaScript script that calls pi's other tools and runs non-LLM models, such as classifiers and image models. Only the script's output reaches the model, so a script can run calls in parallel and filter large results before the model sees them.
file: `packages/coding-agent/src/extensions/codemode/execute.ts`
> const DEFAULT_MAX_OUTPUT_TOKENS = 10_000;
file: `packages/coding-agent/docs/codemode.md`
> - `max_output_tokens` (default 10000) limits the output. Longer output keeps its start and end, and the full text is written to a temp file whose path is included in the result.
file: `packages/coding-agent/docs/codemode.md`
> Listed declarations share a budget of 3000 estimated tokens (`codemode.inlineBudget` in [settings](settings.md#tools)). Scripts find the other tools with `searchTools()`, `describeTool()`, `describeNamespace()`, or by filtering `ALL_TOOLS`.
file: `packages/coding-agent/src/core/mcp-servers.ts`
>  * - `deferred`: not declared to the model until the `tool_search` tool loads them; the model then
>  *   calls them directly. Does not need codemode.

### 6. technique: Skills are progressively disclosed: only each skill's name, description and file location go into the system prompt, and the model reads the full file when the task matches.
file: `packages/coding-agent/src/core/skills.ts`
> "Use the read tool to load a skill's file when the task matches its description."
file: `packages/coding-agent/src/core/skills.ts`
> 		lines.push(`    <name>${escapeXml(skill.name)}</name>`);
> 		lines.push(`    <description>${escapeXml(skill.description)}</description>`);
> 		lines.push(`    <location>${escapeXml(skill.filePath)}</location>`);
file: `packages/coding-agent/docs/skills.md`
> The description determines when the model considers loading the skill. State both what the skill does and when it applies.

### 7. technique: After compaction or handoff the agent gets history_search (FTS keyword search bounded to entries before the context boundary) and history_read tools, plus a system-prompt section telling it not to guess from the summary.
file: `apps/p2/plugins/history/tools.ts`
> "After a compaction or handoff, earlier details are not in your context but still stored. Search with history_search, then read only what you need with history_read (mode tail for what came right before the last boundary). Do not guess from the summary.",
file: `apps/p2/docs/history-tool.md`
> - **Default bound:** only entries before the current context boundary (the latest `pi.compaction` `head` or
>   `pi.reset`), since everything after it is in context. `before` overrides it (any entry id of this conversation).

### 8. technique: Documentation-lift eval runs paired with_docs/without_docs arms each in a fresh container, alternates arm order by run number, and withholds the headline pass rate if any pair is missing, duplicated or errored.
file: `packages/evals/src/plan.ts`
> runNumber % 2 === 1 ? ["without_docs", "with_docs"] : ["with_docs", "without_docs"];
file: `packages/evals/src/report.ts`
> const publishHeadline = blockedPairCount === 0 && pairs.length > 0;
file: `packages/evals/README.md`
> A pair contributes to pass-rate lift only when both arms produce exactly one score. Missing, duplicate, skipped, pending, unscored, or errored arms block the pair. If any pair in an eval set is blocked, headline pass rates are withheld. Missing telemetry remains unavailable rather than being treated as zero.
file: `packages/evals/README.md`
> Use `judgeThreshold: null` for comparative scoring. A low score is data, not an infrastructure failure.

### 9. finding: Measured from the authors' own usage, a real request arrives before an idle prompt-cache entry expires with probability 0.15, and per-session estimates did not beat this constant; cache refreshes are sent only above 0.05 dollars expected savings.
file: `packages/coding-agent/src/core/cache-warmer.ts`
> /** A refresh is sent only when it is expected to save at least this many dollars. */
> const CACHE_WARMING_MINIMUM_EXPECTED_SAVINGS = 0.05;
> /**
>  * Chance that a real request arrives before the cache entry expires while the
>  * agent sits idle. Measured from our own usage; per-session estimates were not
>  * better than this constant.
>  */
> const IDLE_CONTINUATION_PROBABILITY = 0.15;
limits: none stated (no sample size, period or model given; a code comment, not a report)

### 10. idea: Prompt injection can arrive through files, comments, command output and model responses; safety comes from limiting what the agent process can reach (OS user, container, scoped credentials), not from watching transcripts or trust prompts.
file: `packages/coding-agent/docs/security.md`
> Files, comments, instructions, command output, and model responses can steer the model through prompt injection. Project trust controls which project resources load at startup, but it does not make that content or the resulting actions safe.
>
> Safety comes from limiting the files, credentials, processes, and network services Pi can access and affect if a generated action is wrong or hostile. Watching the transcript, using project trust, and reviewing changes do not create a security boundary.

### 11. instance: Agent instructions for concurrent sessions in one checkout: commit only your own files, stage explicit paths, and never run stash/reset/clean commands that would destroy other agents' work (unmeasured).
file: `AGENTS.md`
> Multiple pi sessions may be running in this cwd at the same time, each modifying different files. Git operations that touch unstaged, staged, or untracked files outside your own changes will stomp on other sessions' work.
file: `AGENTS.md`
> - `git reset --hard`, `git checkout .`, `git clean -fd`, `git stash`, `git add -A`, `git add .`, `git commit --no-verify`.
