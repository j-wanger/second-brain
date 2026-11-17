---
repo: eslint__rewrite
url: https://github.com/eslint/rewrite
commit: 52ab336d273aa070af271a749057fc9845a92377
studied: 2026-11-16
files_read: [README.md, packages/mcp/README.md, packages/mcp/CHANGELOG.md, packages/mcp/src/mcp-server.js, packages/mcp/src/mcp-cli.js]
---
Monorepo of ESLint's core support packages (config arrays, plugin kit, migration tools) plus `@eslint/mcp`, a one-tool MCP server that exposes ESLint linting to IDE coding agents.

## Items

### 1. technique: Tool result is wrapped in instructions to the model: a leading line demanding the full list be shown to the user, and a trailing line forbidding fixes unless the user asked
file: `packages/mcp/src/mcp-server.js`
> 		content.unshift({
> 			type,
> 			text: "Here are the results of running ESLint on the provided files. Before doing anything else, you must display the full list to the user:",
> 		});
> 		content.push({
> 			type,
> 			text: "If the user asked to fix any issues found, proceed in fixing them. If the user did not ask to fix issues found, you must ask the user for confirmation before attempting to fix the issues found.",
> 		});
file: `packages/mcp/CHANGELOG.md`
> * Allow MCP server to fix issues when asked to ([#248](https://github.com/eslint/rewrite/issues/248)) ([e54bc88](https://github.com/eslint/rewrite/commit/e54bc880107b6d75cd4951aaf4ee4e64c44503f6))

### 2. instance: Tool schema and description are shaped for client quirks: no `describe()` on schema fields because one MCP client errors on it, so argument guidance (absolute, OS-native paths) lives in the description text (unmeasured)
file: `packages/mcp/src/mcp-server.js`
> // Important: Cursor throws an error when `describe()` is used in the schema.
> const filePathsSchema = {
> 	filePaths: z.array(z.string().min(1)).nonempty(),
> };
file: `packages/mcp/src/mcp-server.js`
> 			"Lint files using ESLint. You must provide a list of absolute file paths to the files you want to lint. The absolute file paths should be in the correct format for your operating system (e.g., forward slashes on Unix-like systems, backslashes on Windows).",

### 3. technique: The stdio MCP server keeps stdout for the protocol and writes its own status line to stderr
file: `packages/mcp/src/mcp-cli.js`
> // Note: do not use console.log() because stdout is part of the server transport
> // eslint-disable-next-line no-console -- Needed to output information
> console.error(`ESLint MCP server is running. cwd: ${process.cwd()}`);
