---
repo: webpro-nl__knip
url: https://github.com/webpro-nl/knip
commit: 3195963cfed44767c05f39678c00cd876897b2e5
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, AI_POLICY.md, .agents/TESTS.md, packages/mcp-server/README.md, packages/mcp-server/src/texts.js, packages/mcp-server/src/tools.js, packages/mcp-server/src/transform.js, packages/mcp-server/src/server.js, packages/docs/src/content/docs/blog/for-editors-and-agents.mdx]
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
