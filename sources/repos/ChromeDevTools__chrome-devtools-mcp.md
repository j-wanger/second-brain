---
repo: ChromeDevTools__chrome-devtools-mcp
url: https://github.com/ChromeDevTools/chrome-devtools-mcp
commit: 81a037939b19a3588ac6a35e06d576af706a3b57
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/design-principles.md, docs/configuration.md, docs/slim-tool-reference.md, CHANGELOG.md, skills/chrome-devtools/SKILL.md, src/tools/snapshot.ts, src/tools/input.ts, src/tools/screenshot.ts, src/tools/performance.ts, src/tools/tools.ts, src/tools/slim/tools.ts, src/utils/WaitForHelper.ts, src/utils/pagination.ts, src/McpPage.ts, src/McpResponse.ts, src/formatters/NetworkFormatter.ts]
---
An MCP server and CLI from the Chrome DevTools team that lets coding agents drive and inspect a live Chrome browser (input, snapshots, network, console, performance traces, memory). Its design notes and code are a worked example of shaping tool output for an agent's context window.

## Items

### 1. idea: Tool output for agents should be a semantic summary, not raw data; large or heavy artifacts belong in files, returned by path or URI rather than inlined.
file: `docs/design-principles.md`
> - **Token-Optimized**: Return semantic summaries. "LCP was 3.2s" is better than 50k lines of JSON. Files are the right location for large amounts of data.
file: `docs/design-principles.md`
> - **Reference over Value**: for heavy assets (screenshots, traces, videos), return a file path or resource URI, never the raw data stream. Some MCP clients support a built-in handling of heavy assets e.g. directly displaying images. This _could_ be an exception.

### 2. technique: Screenshots go to an explicit filePath when given; otherwise any screenshot of 2_000_000 bytes or more is written to a temporary file and only its path is returned; smaller ones are attached inline.
file: `src/tools/screenshot.ts`
> } else if (screenshot.length >= 2_000_000) {
> const {filepath} = await context.saveTemporaryFile(
> screenshot,
> `screenshot${extension}`,
> );
> response.appendResponseLine(`Saved screenshot to ${filepath}.`);

### 3. technique: Text accessibility-tree snapshot as the agent's page view: elements get stable uids that input tools accept, the tool description tells the model to prefer it over screenshots, and a verbose flag (default false) gates the full tree.
file: `src/tools/snapshot.ts`
> description: `Take a text snapshot of the target page based on the a11y tree. The snapshot lists page elements along with a unique
> identifier (uid). Always use the latest snapshot. Prefer taking a snapshot over taking a screenshot. The snapshot indicates the element selected
file: `skills/chrome-devtools/SKILL.md`
> **Element interaction**: Use `take_snapshot` to get page structure with element `uid`s. Each element has a unique `uid` for interaction. If an element isn't found, take a fresh snapshot - the element may have been removed or the page changed.

### 4. technique: Actions wait for their own consequences before returning: after a click or fill the server waits for a possible navigation, then for the DOM to stop mutating for 100 ms (MutationObserver), capped at 3000 ms, both scaled by CPU/network throttling multipliers.
file: `src/utils/WaitForHelper.ts`
> this.#stableDomTimeout = 3000 * cpuTimeoutMultiplier;
> this.#stableDomFor = 100 * cpuTimeoutMultiplier;
> this.#expectNavigationIn = 100 * cpuTimeoutMultiplier;
> this.#navigationTimeout = 3000 * networkTimeoutMultiplier;
file: `src/tools/input.ts`
> const result = await request.page.waitForEventsAfterAction(

### 5. technique: Opt-in post-action state: input tools return a one-line result and only attach a fresh page snapshot when the caller sets includeSnapshot (default false), so the agent pays for page state only when it needs it.
file: `src/tools/input.ts`
> const includeSnapshotSchema = zod
> .boolean()
> .optional()
> .describe('Whether to include a snapshot in the response. Default is false.');
file: `skills/chrome-devtools/SKILL.md`
> - Set `includeSnapshot: false` on input actions unless you need updated page state

### 6. technique: Bounded list and body output: list tools paginate (default page size 20) and network request/response bodies are truncated at 10000 characters with an explicit "... <truncated>" marker; truncated heap results say which limits were reached.
file: `src/utils/pagination.ts`
> const DEFAULT_PAGE_SIZE = 20;
file: `src/formatters/NetworkFormatter.ts`
> const BODY_CONTEXT_SIZE_LIMIT = 10000;
file: `src/formatters/NetworkFormatter.ts`
> return truncateText(text, sizeLimit, {ellipsis: '... <truncated>'});
file: `src/McpResponse.ts`
> `Note: results are truncated, the following limits were reached: ${reached.join(', ')}.`,

### 7. technique: Tool-surface reduction: tools are grouped into categories that can be switched off by flag, and a --slim mode exposes only 3 minimal tools (navigate, evaluate, screenshot) with one-line descriptions for basic tasks.
file: `docs/configuration.md`
> Exposes a "slim" set of 3 tools covering navigation, script execution and screenshots only. Useful for basic browser tasks.
file: `src/tools/slim/tools.ts`
> description: `Loads a URL`,

### 8. instance: Actionable errors for agents: a failed element action names the uid and the concrete reason (for example the element not becoming interactive in time), and stale uids report "not found" so the agent knows to re-snapshot. (unmeasured)
file: `src/tools/input.ts`
> ? 'The element did not become interactive within the configured timeout.'
file: `src/tools/input.ts`
> `Failed to interact with the element with uid ${uid}. ${reason}`,
file: `docs/design-principles.md`
> - **Self-Healing Errors**: Return actionable errors that include context and potential fixes.

### 9. instance: Image context cost is driven by dimensions, not encoded bytes, so screenshot size limits rather than format compression are the lever for context size. (unmeasured)
file: `docs/configuration.md`
> JPEG and WebP are ~3-5x smaller than PNG, which reduces transfer and storage size. To reduce context size use --screenshotMaxWidth / --screenshotMaxHeight, since image tokens scale with dimensions rather than encoded bytes.

### 10. instance: Capability gating with an honest scope statement: a flag disables every entry point for caller-provided JavaScript, and the docs say plainly it is not a sandbox and the client must still validate tool calls. (unmeasured)
file: `docs/configuration.md`
> Set to false to disable the server entry points for evaluating caller-provided JavaScript: evaluation tools (evaluate_script and slim evaluate) are disabled, the initScript parameter in navigate_page is turned off, and navigating to javascript:, data:, or vbscript: URLs is disallowed. This is not a JavaScript sandbox: page scripts and JavaScript triggered through other permitted browser interactions (e.g. clicks or typing) still run.

### 11. instance: Agent-facing contributor rules double as a review checklist for agent tools: tool descriptions must state exact behavior, error paths must still return the partial results the agent needs, and identifiers are issued only for items a tool can resolve later. (unmeasured)
file: `AGENTS.md`
> - [ ] A tool description states the exact behavior, including when a
> parameter is ignored or depends on another parameter.
file: `AGENTS.md`
> - [ ] An error path still produces the artifacts and partial results the
> agent needs before it throws.
file: `AGENTS.md`
> - [ ] An identifier is issued only for items that a tool can resolve later.
