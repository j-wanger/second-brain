---
repo: continuedev__continue
url: https://github.com/continuedev/continue
commit: 5522c6f44ca0ac3528b37244818fbfa39b5af470
studied: 2026-11-16
files_read: [README.md, core/indexing/README.md, .continue/prompts/sub-agent-background.md, .continue/prompts/sub-agent-foreground.md, .continue/checks/anti-slop.md, extensions/cli/AGENTS.md, extensions/cli/spec/permissions.md, extensions/cli/src/compaction.ts, extensions/cli/src/permissions/defaultPolicies.ts, extensions/cli/src/tools/subagent.ts, extensions/cli/src/subagent/executor.ts, extensions/cli/src/tools/readFile.ts, extensions/cli/src/tools/edit.ts, extensions/cli/src/tools/runTerminalCommand.ts, extensions/cli/src/tools/fetch.ts, extensions/cli/src/tools/searchCode.ts, extensions/cli/src/util/truncateOutput.ts, core/tools/systemMessageTools/buildToolsSystemMessage.ts, core/llm/rules/getSystemMessageWithRules.ts]
---
Continue is an open-source coding-agent platform: IDE extensions, a CLI agent (`cn`) with TUI and headless modes, a core library for context, tools, rules and indexing, and repo-level "checks" that run agents over pull requests.

## Items

### 1. technique: Auto-compaction triggers when input tokens (history + system message + tool definitions) reach context limit minus max output minus a buffer of min(max(maxTokens, (1 - 0.8) of usable), 15_000); history is replaced by one LLM summary after the system message
file: `extensions/cli/src/compaction.ts`
> export const AUTO_COMPACT_BUFFER_CAP = 15_000;
> export const AUTO_COMPACT_BUFFER_RATIO = 0.8;
file: `extensions/cli/src/compaction.ts`
>   const ratioCompactionBuffer = Math.ceil(
>     (1 - AUTO_COMPACT_BUFFER_RATIO) * (contextLimit - maxTokens),
>   );
>   const safeCompactionBuffer = Math.max(maxTokens, ratioCompactionBuffer);
>   const compactionBuffer = Math.min(
>     safeCompactionBuffer,
>     AUTO_COMPACT_BUFFER_CAP,
>   );
>
>   const compactionThreshold = contextLimit - maxTokens - compactionBuffer;
file: `extensions/cli/src/compaction.ts`
>     const compactedHistory: ChatHistoryItem[] = systemMessage
>       ? [systemMessage, compactionMessage]
>       : [compactionMessage];

### 2. technique: The compaction prompt asks for a single summary that makes the current stream of work explicit; if history plus prompt overflow, trailing messages are pruned in pairs so the history never ends on a dangling tool call
file: `extensions/cli/src/compaction.ts`
> const COMPACTION_PROMPT =
>   "Please provide a concise summary of our conversation so far, capturing the key context, decisions made, and current state. Format this as a single comprehensive message that preserves all important information needed to continue our work. You do not need to recap the system message, as this will remain. Make sure it is clear what the current stream of work was at the very end prior to compaction so that you can continue exactly where you left off without missing any information.";
file: `extensions/cli/src/compaction.ts`
>  * Prunes chat history by removing messages from the end while ensuring
>  * the history ends with either an assistant message or a tool result message

### 3. technique: Tool outputs are capped per tool: file reads at 100000 chars or 5000 lines (divided by the number of parallel tool calls) and refused with advice to use head/tail/grep; terminal output at 50000 chars keeps the tail
file: `extensions/cli/src/tools/readFile.ts`
> const DEFAULT_READ_FILE_MAX_CHARS = 100000; // ~25k tokens
> const DEFAULT_READ_FILE_MAX_LINES = 5000;
file: `extensions/cli/src/tools/readFile.ts`
>       // Divide limits by parallel tool call count to avoid context overflow
file: `extensions/cli/src/tools/readFile.ts`
>             `Consider using terminal commands like 'head', 'tail', 'sed', or 'grep' to read targeted parts of the file.`,
file: `extensions/cli/src/tools/runTerminalCommand.ts`
> const DEFAULT_BASH_MAX_CHARS = 50000; // ~12.5k tokens
> const DEFAULT_BASH_MAX_LINES = 1000;
file: `extensions/cli/src/util/truncateOutput.ts`
>  * Truncates output from the beginning to fit within limits, preserving the end.
>  * This is the preferred truncation strategy for command output where the most
>  * recent output is typically most relevant.

### 4. technique: The edit tool refuses to edit a file the agent has not read this session, returning an error that names the read tool
file: `extensions/cli/src/tools/edit.ts`
>   if (!readFilesSet.has(resolvedPath)) {
file: `extensions/cli/src/tools/edit.ts`
>       `You must use the ${readFileTool.name} tool to read ${file_path} before editing it.`,

### 5. technique: Tool permissions are allow / ask / exclude, matched first-wins with argument globs; excluded tools are hidden from the model, and plan mode excludes write tools as an absolute override of user config
file: `extensions/cli/spec/permissions.md`
> - `exclude`: This tool will be completely excluded, so the model won't even know it exists
file: `extensions/cli/spec/permissions.md`
> - `Read(**/*.ts)` matches any call to the `Read` tool where the primary parameter matches the glob pattern `**/*.ts`.
file: `extensions/cli/src/permissions/defaultPolicies.ts`
> // Plan mode: Complete override - exclude all write operations, allow only reads and bash
> export const PLAN_MODE_POLICIES: ToolPermissionPolicy[] = [
>   { tool: "Edit", permission: "exclude" },
>   { tool: "MultiEdit", permission: "exclude" },
>   { tool: "Write", permission: "exclude" },

### 6. instance: The headless-permission spec says headless uses the same defaults and exits on `ask` tools, but the code auto-allows Bash and all other tools in headless mode; plan mode also allows Bash despite being "read-only" (unmeasured)
file: `extensions/cli/spec/permissions.md`
> - **Headless mode**: Same default policies, but tools requiring confirmation (`ask`) will cause the process to exit with an error message
file: `extensions/cli/src/permissions/defaultPolicies.ts`
>   // MCP and Bash are ask in TUI mode, auto in headless
>   if (isHeadless) {
>     policies.push({ tool: "Bash", permission: "allow" });
>     policies.push({ tool: "*", permission: "allow" });
file: `extensions/cli/src/permissions/defaultPolicies.ts`
>   // TODO address bash read only concerns, maybe make permissions more granular
>   { tool: "Bash", permission: "allow" },

### 7. technique: A sub-agent runs in a fresh history holding only its prompt, with the parent system message plus an agent-specific one; only its last message returns to the parent, wrapped with a status tag, and all its tools are allowed
file: `extensions/cli/src/subagent/executor.ts`
>     // allow all tools for now
>     // todo: eventually we want to show the same prompt in a dialog whether asking whether that tool call is allowed or not
file: `extensions/cli/src/subagent/executor.ts`
>       // The last message (mostly) contains the important output to be submitted back to the main agent
file: `extensions/cli/src/tools/subagent.ts`
>       const output = [
>         result.response,
>         "<task_metadata>",
>         `status: ${result.success ? "completed" : "failed"}`,
>         "</task_metadata>",
>       ]

### 8. technique: Rules are injected into the system message conditionally: alwaysApply or root-level rules without globs are global; others apply only when files named in the message or context match their globs/regex, and a nested rule only to files under its directory
file: `core/llm/rules/getSystemMessageWithRules.ts`
>   // Root-level rules with no globs or regex are implicitly global
file: `core/llm/rules/getSystemMessageWithRules.ts`
>     // Filter to only files in this directory or its subdirectories
>     const filesInRuleDirectory = filePaths.filter((filePath) =>
>       isFileInDirectory(filePath, ruleDirPath),
>     );

### 9. technique: For models without native tool calling, tool definitions are rendered into a tagged block of the system message with example calls, and tool calls are parsed back out of the text
file: `core/tools/systemMessageTools/buildToolsSystemMessage.ts`
> export const TOOL_INSTRUCTIONS_TAG = "<tool_use_instructions>";
file: `core/tools/systemMessageTools/buildToolsSystemMessage.ts`
>     instructions.push(`\nFor example, this tool definition:\n`);
>     instructions.push(framework.exampleDynamicToolDefinition);
>     instructions.push("\nCan be called like this:\n");
>     instructions.push(framework.exampleDynamicToolCall);

### 10. technique: The codebase index is content-addressed: files are keyed by content hash and tagged per branch, so switching branches only re-indexes new content, and progress is recorded per file so an interrupted run does not falsely mark files indexed
file: `core/indexing/README.md`
> Continue uses a tagging system along with content addressing to ensure that nothing needs to be indexed twice. When you change branches, Continue will only re-index the files that are newly modified and that we don't already have a copy of.
file: `core/indexing/README.md`
> These progress updates are used to officially mark a file as having been indexed, so that if the extension is closed mid-indexing we don't falsely record progress.

### 11. instance: Code-review "checks" are markdown prompts in the repo that an agent runs over changed files, each scoped tightly (one concern, at most one file, do nothing if clean) (unmeasured)
file: `.continue/checks/anti-slop.md`
> Please look around at the files that were changed. If there are any with "AI slop" patterns, make targeted changes to clean them up. Stick to a single file maximum. If no changes are necessary, then do nothing.
