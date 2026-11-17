---
repo: webpro-nl__knip
url: https://github.com/webpro-nl/knip
commit: 3195963cfed44767c05f39678c00cd876897b2e5
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, AI_POLICY.md, .agents/TESTS.md, packages/mcp-server/README.md, packages/mcp-server/src/texts.js, packages/mcp-server/src/tools.js, packages/mcp-server/src/transform.js, packages/mcp-server/src/server.js, packages/docs/src/content/docs/blog/for-editors-and-agents.mdx, .agents/PLUGINS.md, .agents/PERFORMANCE.md, .agents/MODULE-GRAPH.md, .agents/COMPILERS.md, .github/copilot-instructions.md, packages/mcp-server/src/curated-resources.js, packages/mcp-server/src/cli.js, packages/docs/src/content/docs/reference/configuration-hints.md]
deepened: 2026-11-16
---
Knip finds unused files, dependencies and exports in JS/TS projects; it ships an MCP server (run tool, docs tool, docs-as-resources, a configure prompt) built so a coding agent can configure and run it unattended.

## Items

### 1. technique: Tool output for agents is capped at 50 unused files and 50 issues per type, with a truncated flag, full per-type counters, and a workspace parameter to drill into one package.
file: `packages/mcp-server/src/tools.js`
> const MAX_UNUSED_FILES = 50;
> const MAX_ISSUES_PER_TYPE = 50;
file: `packages/mcp-server/src/texts.js`
> - truncated: true when the sample was capped; read counters for totals, or scope with workspace to see the rest

### 2. technique: The tool result carries a state-dependent next-step hint chosen in code (looks unconfigured, clean and done, or review config), so the agent gets guidance and a stop signal matched to what it just saw.
file: `packages/mcp-server/src/tools.js`
> const reviewHint = maybeUnconfigured
>     ? UNCONFIGURED_HINT
>     : isClean
>       ? CLEAN_HINT
>       : options.configFilePath && totalIssues > 0
>         ? CONFIG_REVIEW_HINT
>         : undefined;
file: `packages/mcp-server/src/texts.js`
> 'No issues and no configuration hints: Knip is happy. Many projects need no knip.json (plugins are auto-detected), so this is a complete, successful result with nothing more to configure.';

### 3. technique: Product docs are served to agents as tool/MCP resources, transformed for cold reading: frontmatter, MDX imports and JSX stripped, and relative links rewritten into topic ids the agent can pass back to the docs tool.
file: `packages/mcp-server/src/transform.js`
> * Make a doc page self-contained for an agent reading it cold via MCP: strip
>  * frontmatter and MDX import/export statements, flatten `<Tabs>`/`<TabItem>` and
>  * Starlight asides to plain markdown, drop remaining standalone JSX/HTML tags,
>  * and rewrite relative doc links to `knip-docs` topic paths. Code fences are left
file: `packages/mcp-server/src/texts.js`
> export const DOC_TOOL_DESCRIPTION = `Fetch a Knip doc by topic id, or by any docs path. Consult it to resolve a finding, hint, or error instead of guessing.

### 4. instance: The agent workflow prompt defines an explicit done-condition and warns against over-action (adding config for its own sake) (unmeasured).
file: `packages/mcp-server/src/texts.js`
> 4. Repeat steps 2-3 until configuration hints are gone and remaining issues are genuine findings
>
> You're done when there are no configuration hints and the issues are genuine (or zero). Many projects need NO knip.json: Knip auto-detects plugins, so configFile exists:false with zero hints is a good, complete result. Don't add configuration just to have it.

### 5. instance: AGENTS.md routes the agent to topic guides in `.agents/` only when a task touches that area, and requires reproduce-first and fail-before-fix verification for bug reports (unmeasured).
file: `AGENTS.md`
> - If creating, modifying, or reviewing a plugin, read [PLUGINS.md][4] first.
> - If modifying core module graph, AST traversal, or CLI sequence, read
>   [MODULE-GRAPH.md][5] first.
file: `AGENTS.md`
> - When given a bug report, first confirm the behavior is actually wrong.
>   Reproduce, then check if the reported behavior is correct-by-design before
>   writing any fix.
file: `AGENTS.md`
> - For a fix, revert the source change and confirm the new test fails for the
>   reported reason.

### 6. instance: Contribution policy accepts AI-generated code but rejects agent-opened issues/PRs with no human who reviewed and stands behind them, and unreproduced reports (unmeasured).
file: `AI_POLICY.md`
> - Unreviewed AI output, or changes nobody can explain.
> - Issues and pull requests opened by agents or bots without a person who
>   reviewed them and stands behind them.
> - Reports or fixes for problems that weren't reproduced.

### 7. idea: Give agents a negative-results memory: an agent-facing reference lists measured dead ends ("don't re-chase") and code that looks removable but is load-bearing ("don't simplify"), each with its reason, so agents do not redo falsified work.
file: `.agents/PERFORMANCE.md`
> What the performance work on knip core has established: where time goes, what
> shipped, what's a proven dead end, what's load-bearing, the architectural
> constraints, and the levers worth pursuing.
file: `.agents/PERFORMANCE.md`
> ## 5. Dead ends (measured; don't re-chase)
file: `.agents/PERFORMANCE.md`
> ## 6. Load-bearing (don't "simplify")
>
> Much of the glob and gitignore intricacy exists for a specific, tested reason.
> Each of these looks removable but isn't:

### 8. finding: Benchmark readings taken while other agents ran on the same machine swung from +4% to -4% on the same comparison, above the ~3% noise floor the repo sets for mid and large repos; the rule is one run at a time on an idle machine with 5-run warm means.
file: `.agents/PERFORMANCE.md`
> - **Use 5-run warm means, minimum.** Small-repo variance swings 5–10% or more,
>   so a 1–2% effect needs many samples. Reject anything under the noise floor:
>   roughly 3% on mid and large repos, 10% on small ones.
file: `.agents/PERFORMANCE.md`
> - **Measure on an idle machine.** Readings taken while other agents ran swung
>   from +4% to -4% on the same comparison, and a full run on a large repo can
>   exceed 1 GB RSS, so run one at a time.
limits: none stated (number of runs, machines and agents not given).
