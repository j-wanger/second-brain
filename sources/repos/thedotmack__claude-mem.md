---
repo: thedotmack__claude-mem
url: https://github.com/thedotmack/claude-mem
commit: 02584c4ac9d92fea45adf5c61e22c546b5738621
studied: 2026-11-16
files_read: [README.md, docs/public/smart-explore-benchmark.mdx, docs/public/file-read-gate.mdx, docs/public/progressive-disclosure.mdx, tests/evals/read-gate/README.md, src/cli/handlers/file-context.ts, src/sdk/prompts.ts, src/sdk/hardened-options.ts, src/shared/SettingsDefaultsManager.ts]
---
Claude-mem is a persistent-memory plugin for Claude Code and other coding-agent harnesses: lifecycle hooks capture tool use, a separate tool-less "observer" model compresses it into typed observations stored in SQLite/Chroma, and later sessions get an index injected plus MCP tools to search and fetch details.

## Items

### 1. finding: Denying whole-file Reads of files with memory history (redirecting to outline/unfold or targeted reads) cut per-run cost 38% (Sonnet) and 30% (Opus) on a 49 KB file, but on a 19 KB file an earlier gate cost Opus 20% more.
file: `tests/evals/read-gate/README.md`
> | `carrier-tariffs.ts`, 941 lines, 49 KB | $0.077 vs $0.124 (-38%) | $0.171 vs $0.243 (-30%) |
> | `rate-calculator.ts`, 513 lines, 19 KB (under the deny size) | $0.073 vs $0.074 (-1%) | $0.142 vs $0.142 (0%) |
file: `tests/evals/read-gate/README.md`
> The small-file cases are why the deny size exists. Before it, the gate also denied the small file, and the same question cost Sonnet 6% less with the gate on but Opus 20% more. Opus ran `smart_outline` and then read about 70% of the file through targeted Reads, so the block saved almost nothing and still cost four extra turns, each re-reading the whole context. On the large file the same block saved 35% on Sonnet and 32% on Opus.
file: `tests/evals/read-gate/README.md`
> **`claude-sonnet-5-5`, 3 runs per case, eval cost $1.20**
file: `tests/evals/read-gate/README.md`
> **`claude-opus-5-5`, 2 runs per case, eval cost $1.59**
limits: one question per file on two synthetic fixtures; 3 runs per case on claude-sonnet-5-5, 2 on claude-opus-5-5; run 2026-10-06 on Claude Code 2.1.291; cost from list-price estimates; graders are regex/tool_used only; the authors note pointed questions never trigger a whole-file Read, so prompts were rewritten to ask for walkthroughs.

### 2. idea: Blocking an expensive tool call is not free: each redirected turn re-reads the whole context, so a deny only pays off when the content it keeps out is large; gate by size.
file: `src/cli/handlers/file-context.ts`
>  * The File Read Gate denies a whole-file Read only from this size up; smaller
>  * files get the timeline as context. A deny costs turns: the denied Read and
>  * every smart-tool or targeted Read after it, each re-reading the whole
>  * context, against the file it keeps out.

### 3. technique: PreToolUse Read hook: files under 1,500 bytes pass untouched; with memory history a file gets its observation timeline (up to 15 items) as context; code files of 32 KB+ are denied with pointers to cheaper tools; worker lookup has a 3 s budget and fails open.
file: `src/cli/handlers/file-context.ts`
> const FILE_CONTEXT_MIN_BYTES = 1_500;
file: `docs/public/file-read-gate.mdx`
> - Files under **1,500 bytes** get nothing: no timeline and no block. At that size, reading the file costs about as much as the timeline would.
file: `docs/public/file-read-gate.mdx`
>    Query worker: GET /api/observations/by-file (3 s budget)
file: `src/cli/handlers/file-context.ts`
> export const FILE_READ_GATE_DENY_MIN_BYTES = 32 * 1024;
file: `src/cli/handlers/file-context.ts`
> const DISPLAY_LIMIT = 15;
file: `src/cli/handlers/file-context.ts`
> // makes every Read wait on it. One budget covers the whole worker round trip
> // (liveness check + by-file query); a slow or absent worker fails open.
> export const FILE_CONTEXT_WORKER_BUDGET_MS = 3_000;
file: `docs/public/file-read-gate.mdx`
> The titles below are history from earlier sessions, not the file's current contents.

### 4. finding: AST-based code navigation tools (search/outline/unfold) used 17.8x fewer tokens than a Grep/Glob/Read explore subagent for discovery and 19.4x fewer for targeted reads across 5 queries, and returned complete source where the agent truncated 1 of 5.
file: `docs/public/smart-explore-benchmark.mdx`
> | Discovery (cross-file search) | ~14,200 tokens | ~252,500 tokens | **17.8x cheaper** |
> | Targeted reads (specific symbols) | ~5,650 tokens | ~109,400 tokens | **19.4x cheaper** |
> | End-to-end (search + read) | ~4,200 tokens | ~45,000 tokens | **10-12x cheaper** |
> | Completeness | 5/5 full source returned | 4/5 (truncated longest method) | Smart Explore more reliable |
file: `docs/public/smart-explore-benchmark.mdx`
> - **Codebase**: claude-mem (`src/` directory, 194 TypeScript files, 1,206 parsed symbols)
> - **Model**: Claude Opus 4.6 for both approaches
> - **Measurement**: Token counts from tool response metadata (`total_tokens` for Explore agents, self-reported `~N tokens for folded view` for Smart Explore)
limits: single codebase (claude-mem's own src/), 5 queries, one run each, Claude Opus 4.6; Smart Explore token counts are self-reported approximations; the Explore agent output includes synthesized prose the tools do not give, and the authors say neither approach is universally better (agent wins on cross-cutting "how does X work" questions); an initial round was discarded because agents used the smart tools despite instructions.

### 5. technique: Observer input truncation: each tool parameter/outcome field is capped at 16k chars, keeping the head 60% and tail 30% with an explicit elided marker, and the observer is told not to infer the elided range; image payloads are stripped by content-block shape.
file: `src/sdk/prompts.ts`
> export const OBS_PROMPT_FIELD_MAX_CHARS = 16_000;
> const OBS_PROMPT_FIELD_HEAD_RATIO = 0.6;
> const OBS_PROMPT_FIELD_TAIL_RATIO = 0.3;
file: `src/sdk/prompts.ts`
> // 16k chars ≈ ~4k tokens (4 chars/token rough estimate). Two fields per
file: `src/sdk/prompts.ts`
> // Head/tail ratio (60% / 30%) keeps the start of the field (where most
file: `src/sdk/prompts.ts`
> If a <parameters> or <outcome> block above contains an "<elided chars=... />" marker, that field was truncated to fit the observer's context window. Describe only what you can see in the kept portion and do not infer details about the elided range.
file: `src/sdk/prompts.ts`
> // Stripping generically, on the shape of the content block, rather than by
> // tool name: CLAUDE_MEM_SKIP_TOOLS needs every screenshot-producing tool
> // enumerated ahead of time, and it drops the observation entirely instead of
> // keeping the part that has signal.

### 6. technique: A background summariser agent that sees untrusted tool output is locked to zero tools by several independent layers (empty tool list, empty auto-approve, deny list, dontAsk mode, a canUseTool that denies and audits, cwd jail, no MCP or settings inheritance).
file: `src/sdk/hardened-options.ts`
>  * The Observer/KnowledgeAgent system prompts assert "You do not have access to
>  * tools" (see plugin/modes/*.json — `system_identity`). Historically that
>  * guarantee was enforced ONLY by `disallowedTools`. If a future SDK release
>  * shipped a new built-in tool that was not in our deny-list, the Observer could
>  * autonomously call Edit/Write/Bash on the user's source tree.
file: `src/sdk/hardened-options.ts`
>  * The redundancy IS the security property: removing any one layer must not
>  * re-open the gap.

### 7. technique: A restarted summariser generation receives the same session-start memory block a new user session gets, wrapped with an instruction not to re-record it.
file: `src/sdk/prompts.ts`
> The context above is what you have already recorded for this work. Continue from
> there: do not re-record it, and do not treat its absence from the conversation
> above as meaning the work did not happen.`;

### 8. instance: Layered memory retrieval: a compact index with IDs first (~50-100 tokens/result), then a timeline around hits, then full observations only for chosen IDs (~500-1,000 tokens/result); the "~10x" saving is claimed, not measured here (unmeasured)
file: `README.md`
> 1. **`search`** - Get compact index with IDs (~50-100 tokens/result)
> 2. **`timeline`** - Get chronological context around interesting results
> 3. **`get_observations`** - Fetch full details ONLY for filtered IDs (~500-1,000 tokens/result)
file: `README.md`
> - **~10x token savings** by filtering before fetching details
