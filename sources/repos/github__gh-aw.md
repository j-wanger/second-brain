---
repo: github__gh-aw
url: https://github.com/github/gh-aw
commit: 518f50e79b4926caa1d460f135812bc643d851dd
studied: 2026-11-16
files_read: [README.md, docs/src/content/docs/introduction/architecture.mdx, docs/src/content/docs/reference/frontmatter.md, docs/src/content/docs/patterns/deterministic-ops.md, docs/src/content/docs/experimental/experiments.md, docs/src/content/docs/blog/2026-09-01-why-playwright-cli-replaces-playwright-mcp.md, docs/src/content/docs/blog/2026-10-27-activation-gate.md, docs/src/content/docs/blog/2026-06-02-agent-of-the-day.md, docs/src/content/docs/blog/2026-01-13-meet-the-workflows-campaigns.md, docs/src/content/docs/blog/2026-01-13-meet-the-workflows-documentation.md, docs/src/content/docs/blog/2026-01-13-meet-the-workflows-continuous-style.md, docs/adr/27137-add-ambient-context-metric.md, docs/adr/27479-comment-memory-file-based-agent-memory-with-github-persistence.md, .changeset/patch-mount-mcp-servers-as-clis.md, schema-demos/schema-demo-max-turn-cache-misses.md, actions/setup/md/threat_detection.md, actions/setup/js/comment_memory_helpers.cjs, actions/setup/js/sanitize_content_core.cjs, actions/setup/js/collect_ndjson_output.cjs, actions/setup/js/pick_experiment.cjs, pkg/cli/token_usage_parse.go, pkg/constants/constants.go]
---
GitHub Agentic Workflows: a compiler that turns Markdown-plus-frontmatter agent workflows into GitHub Actions jobs, running coding agents (Copilot, Claude Code, Codex, Gemini, Pi) sandboxed and read-only, with writes, cost and security enforced by surrounding deterministic jobs.

## Items

### 1. technique: Agent job is read-only; its writes are buffered as structured "safe outputs" and applied by a separate job after validation, which rejects unexpected types and any item beyond a per-type maximum.
file: `docs/src/content/docs/introduction/architecture.mdx`
> The SafeOutputs subsystem enforces permission isolation by ensuring that agent execution never has direct write access to external state. The agent job runs with minimal read-only permissions, while write operations are deferred to separate jobs that execute only after the agent completes. This separation ensures that even a fully compromised agent cannot directly modify repository state.
file: `actions/setup/js/collect_ndjson_output.cjs`
>         const maxAllowed = getMaxAllowedForType(itemType, expectedOutputTypes);
>         if (typeCount >= maxAllowed) {
>           rejectItem(`Line ${i + 1}: Too many items of type '${itemType}'. Maximum allowed: ${maxAllowed}.`);

### 2. technique: A second, isolated LLM pass with a security-analyst prompt reviews the agent's output, patch and memory files before writes apply, answering in one line of JSON booleans; a detector failure counts as no verdict, not clean.
file: `actions/setup/md/threat_detection.md`
> You are a security analyst tasked with analyzing agent output and code changes for potential security threats.
file: `actions/setup/md/threat_detection.md`
>     THREAT_DETECTION_RESULT:{"prompt_injection":false,"secret_leak":false,"malicious_patch":false,"reasons":[]}
file: `docs/src/content/docs/introduction/architecture.mdx`
> - **Isolated Execution**: The detection agent runs in a separate job with no write permissions and no access to the original agent's runtime state

### 3. technique: Untrusted issue/PR text is sanitized before reaching the agent: truncated to 524288 chars / 65000 lines, control chars stripped, HTML comments and invisible markdown link titles removed, XML tags converted, non-allowlisted URLs redacted.
file: `actions/setup/js/sanitize_content_core.cjs`
>  * @param {number} [maxLength] - Maximum length of content (default: 524288)
file: `actions/setup/js/sanitize_content_core.cjs`
>  * @param {number} [maxLines] - Maximum number of lines (default: 65000)
file: `actions/setup/js/sanitize_content_core.cjs`
>   // Remove markdown link titles — a steganographic injection channel analogous to HTML comments.
>   // Quoted title text ([text](url "TITLE") and [ref]: url "TITLE") is invisible in GitHub's
>   // rendered markdown (shown only as hover-tooltips) but reaches the AI model verbatim.
file: `actions/setup/js/sanitize_content_core.cjs`
>   // URI filtering - replace non-https protocols with "(redacted)"
>   sanitized = applyURLSanitizationPolicy(sanitized, allowedDomains);

### 4. technique: Cross-run memory is exposed as plain markdown files the agent edits with its normal tools, pre-materialized before and auto-synced after the run, capped at 16 KiB per file and 48 KiB total; no memory tool call needed.
file: `docs/adr/27479-comment-memory-file-based-agent-memory-with-github-persistence.md`
> Requiring agents to explicitly call a `comment_memory` safe-output tool to write memory would add cognitive overhead—agents could forget to call it, call it inconsistently, or produce memory that only captures the tail of a run rather than its full evolution.
file: `actions/setup/js/comment_memory_helpers.cjs`
> const COMMENT_MEMORY_MAX_FILE_BYTES = 16 * 1024;
> const COMMENT_MEMORY_MAX_TOTAL_BYTES = 48 * 1024;
file: `actions/setup/js/comment_memory_helpers.cjs`
> const COMMENT_MEMORY_CODE_FENCE = "``````";
Note: the ADR specifies `<comment-memory id="...">` XML markers; the current code stores blocks in code fences tagged `gh-aw-comment-memory:<id>` instead.

### 5. technique: "Ambient context" (system prompt, tools, memory) is measured as the input plus cache-read tokens of the chronologically first LLM call in a run, before history accumulates.
file: `docs/adr/27137-add-ambient-context-metric.md`
> The first LLM invocation in a run is a natural proxy for ambient context size because it fires before the agent has accumulated any conversation history, so its input token count primarily reflects the static context loaded at startup.
file: `docs/adr/27137-add-ambient-context-metric.md`
> 5. Implementations **MUST** set `aic` to `input_tokens + cache_read_tokens` for the ambient context metric.
file: `pkg/cli/token_usage_parse.go`
> func extractAmbientContextMetrics(entries []TokenUsageEntry) *AmbientContextMetrics {

### 6. technique: The compiler configures proxy-side run guardrails: a 500-call turn cap by default, a block after 5 consecutive prompt-cache misses, and an AI-credit budget with steering warnings at 80%, 90%, 95% and 99%.
file: `pkg/constants/constants.go`
> const DefaultMaxRuns = 500
file: `pkg/constants/constants.go`
> const DefaultMaxTurnCacheMisses = 5
file: `docs/src/content/docs/reference/frontmatter.md`
> Sets the AWF AI Credits budget used for cost enforcement. It is enabled by default and defaults to `1000` (`1k`) when omitted. Steering (budget-warning messages at 80%, 90%, 95%, and 99% of the budget) is enabled by default. Use plain integers or `K`/`M` suffixes such as `100000K` or `100M`. Set to a negative value to disable both budget enforcement and steering.

### 7. technique: A/B experiments on prompt wording, model or sub-agent delegation: each run picks the variant with the lowest invocation count (random tie-break) or by weight, with counts persisted in a state file across runs.
file: `actions/setup/js/pick_experiment.cjs`
>  *   When weight is provided the variant is chosen by weighted-random selection.
>  *   Otherwise the variant with the lowest invocation count is selected next (ties are
>  *   broken by random selection, ensuring no variant is systematically favoured on the
>  *   first run or whenever counts are equal).
file: `docs/src/content/docs/experimental/experiments.md`
> - whether to delegate to a sub-agent

### 8. instance: Built-in browser tool switched from an MCP server to a CLI the agent calls from bash, so no tool schema is paid for in context every turn (unmeasured).
file: `docs/src/content/docs/blog/2026-09-01-why-playwright-cli-replaces-playwright-mcp.md`
> MCP servers advertise their tools to the agent by loading a schema for every available function into the model's context window. Playwright MCP exposes a wide surface of browser-automation tools — navigation, snapshots, clicks, evaluation, tracing, and more — and all of that schema has to be paid for in tokens on every turn, whether or not the agent uses most of it.
file: `.changeset/patch-mount-mcp-servers-as-clis.md`
> Added opt-in MCP CLI mounting via `tools.mount-as-clis: true`, which exposes eligible MCP servers as local CLI wrappers on `PATH` and updates prompt/config wiring so agents use those wrappers.

### 9. instance: Deterministic steps fetch and precompute data into files before the agent runs, so the agent only reasons over prepared inputs (unmeasured).
file: `docs/src/content/docs/patterns/deterministic-ops.md`
> GitHub Agentic Workflows can combine deterministic computation ([`steps:`](/gh-aw/reference/steps-jobs/#custom-steps-steps) and [`jobs:`](/gh-aw/reference/steps-jobs/#custom-jobs-jobs)) with AI reasoning, enabling hybrid agentic data preprocessing. This pattern can reliably collect and prepare data, then the AI agent reads the results and generates insights. Use this for data aggregation, report generation, trend analysis, auditing, and any hybrid pipeline.

### 10. instance: Start-time admission gate asks a central authority for per-run credit allowances before inference, explicitly cooperative rather than a hard cap (unmeasured).
file: `docs/src/content/docs/blog/2026-10-27-activation-gate.md`
> Admission remains cooperative. Workflow editors can remove participation, repository-variable administrators can override organization defaults, and concurrent runs can overshoot a shared budget. Hard quotas, reservations, and mid-run cancellation require independently enforced backend controls.

### 11. finding: Merge rates of agent-proposed PRs in the authors' own repo vary widely by workflow: Plan Command 514/761 (67%), Documentation Unbloat 88/103 (85%), exploratory Documentation Noob Tester 9/21 (43%).
file: `docs/src/content/docs/blog/2026-01-13-meet-the-workflows-campaigns.md`
> - **[Plan Command](https://github.com/githubnext/agentics/blob/main/workflows/plan.md?plain=1)** - Breaks down issues into actionable sub-tasks via `/plan` command - **514 merged PRs out of 761 proposed (67% merge rate)**
file: `docs/src/content/docs/blog/2026-01-13-meet-the-workflows-documentation.md`
> - **[Documentation Unbloat](https://github.com/githubnext/agentics/blob/main/workflows/unbloat-docs.md?plain=1)** - Reviews and simplifies documentation by reducing verbosity - **88 merged PRs out of 103 proposed (85% merge rate)**  
file: `docs/src/content/docs/blog/2026-01-13-meet-the-workflows-documentation.md`
> Documentation Noob Tester deserves special mention for its exploratory nature. It has produced **9 merged PRs out of 21 proposed (43% merge rate)** through a causal chain: 62 discussions analyzed → 21 issues created → 21 PRs. The lower merge rate reflects this workflow's exploratory nature - it identifies many potential improvements, some of which are too ambitious for immediate implementation.
limits: self-reported in the project's own blog on one repository; PRs attributed through causal chains (discussion → issue → PR, often implemented by a different agent); no control or baseline; snapshot as of January 2026.

### 12. finding: Daily token use across the repo's agent workflows rose from ~80.1M/day (April 2026) to ~101.8M/day (late May), peaking at 138 million on May 29, while run counts stayed flat; growth came from turns per run and workflow-catalog growth.
file: `docs/src/content/docs/blog/2026-06-02-agent-of-the-day.md`
> The headline: daily token consumption in gh-aw **nearly doubled** over two months, peaking at **138 million tokens on May 29** — the highest single day in the entire dataset.
file: `docs/src/content/docs/blog/2026-06-02-agent-of-the-day.md`
> | April 2026 (21 days) | ~80.1M | ~713 |
> | Early May (days 1–5) | ~62.1M | — |
> | Late May (days 20–29) | **~101.8M** | ~900 |
file: `docs/src/content/docs/blog/2026-06-02-agent-of-the-day.md`
> Run counts stayed nearly flat the whole time — capped near 100/day by the collector's limit. More runs weren't the culprit. The growth was coming from *within* each run.
limits: analysis produced by an agent (Scout) and reported in an agent-written blog post; run count capped near 100/day by the collector; data gaps May 6–19 from API rate-limit failures; one repository.
