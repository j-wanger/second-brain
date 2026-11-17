---
repo: continuedev__continue
url: https://github.com/continuedev/continue
commit: 5522c6f44ca0ac3528b37244818fbfa39b5af470
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, core/indexing/README.md, .continue/prompts/sub-agent-background.md, .continue/prompts/sub-agent-foreground.md, .continue/checks/anti-slop.md, extensions/cli/AGENTS.md, extensions/cli/spec/permissions.md, extensions/cli/src/compaction.ts, extensions/cli/src/permissions/defaultPolicies.ts, extensions/cli/src/tools/subagent.ts, extensions/cli/src/subagent/executor.ts, extensions/cli/src/tools/readFile.ts, extensions/cli/src/tools/edit.ts, extensions/cli/src/tools/runTerminalCommand.ts, extensions/cli/src/tools/fetch.ts, extensions/cli/src/tools/searchCode.ts, extensions/cli/src/util/truncateOutput.ts, core/tools/systemMessageTools/buildToolsSystemMessage.ts, core/llm/rules/getSystemMessageWithRules.ts, .continue/checks/stale-comments.md, .continue/checks/update-agents-md.md, .continue/checks/security-audit.md, .continue/checks/setup-scripts.md, .continue/agents/breaking-change-detector.md, .continue/agents/test-coverage.md, .continue/rules/overeager.md, .continue/rules/personality.md, .continue/rules/llm-specificity.md, .continue/rules/navigating-responses.md, .continue/rules/programming-principles.md, skills/cn-check/SKILL.md, extensions/cli/spec/modes.md, extensions/cli/spec/mcp.md, extensions/cli/spec/testing-strategies.md, extensions/cli/spec/otlp-metrics.md, extensions/cli/src/commands/review/worktree.ts, extensions/cli/src/commands/review/reviewWorker.ts, extensions/cli/src/commands/review/diffContext.ts, extensions/cli/src/commands/devbox-entrypoint.md, extensions/cli/src/commands/serve.ts, docs/ide-extensions/agent/how-it-works.mdx, docs/ide-extensions/plan/how-it-works.mdx, docs/ide-extensions/autocomplete/how-it-works.mdx, docs/customize/deep-dives/rules.mdx, docs/customize/deep-dives/model-capabilities.mdx, docs/guides/codebase-documentation-awareness.mdx, docs/guides/instinct.mdx, core/nextEdit/README.md, core/llm/defaultSystemMessages.ts, core/llm/countTokens.ts, core/llm/getAdjustedTokenCount.ts, core/autocomplete/templating/filtering.ts, core/autocomplete/context/ranking/index.ts, core/tools/definitions/requestRule.ts, core/tools/definitions/readSkill.ts, core/tools/implementations/requestRule.ts]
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

### 12. technique: each review check runs in a forked worker inside its own temporary git worktree that mirrors the user's tree, with that state committed first so the captured diff is only the agent's edits; no edits means pass, and the diff in the prompt is cut at 50KB with a note to read the changed files
file: `extensions/cli/src/commands/review/worktree.ts`
>   // Commit the initial state so captureWorktreeDiff only captures agent changes
file: `extensions/cli/src/commands/review/diffContext.ts`
> const MAX_DIFF_SIZE = 50 * 1024; // 50KB
file: `extensions/cli/src/commands/review/reviewWorker.ts`
>     prompt += `\nNote: The diff was truncated due to size. You may use Read tool to view the full content of the changed files listed above — but do NOT explore beyond them.\n`;
file: `extensions/cli/src/commands/review/reviewWorker.ts`
> - Do NOT report pre-existing issues in unchanged code — even in files that appear in the diff, only the changed lines are in scope.
file: `extensions/cli/src/commands/review/reviewWorker.ts`
> - If there are no violations in the changed code, do NOT edit any files. State that no issues were found and exit.
file: `skills/cn-check/SKILL.md`
> 6. **Report** — Renders results: pass (no changes), fail (patch produced), or error

### 13. technique: IDE chat history is fitted to the context window by first reserving the system message, tools, the last user or tool-call sequence, min(1000, maxTokens) output tokens and a safety buffer of min(1000, 0.02 of context), then dropping oldest messages and any orphaned tool results; it errors if the reserved parts do not fit
file: `core/llm/countTokens.ts`
> const MAX_TOKEN_SAFETY_BUFFER = 1000;
> const TOKEN_SAFETY_PROPORTION = 0.02;
file: `core/llm/countTokens.ts`
> const MIN_RESPONSE_TOKENS = 1000;
file: `core/llm/countTokens.ts`
>   const minOutputTokens = Math.min(MIN_RESPONSE_TOKENS, maxTokens);
file: `core/llm/countTokens.ts`
>  * - Always preserve the last user/tool message sequence (including any associated assistant message with tool calls)
>  * - Always preserve the system message and tools
>  * - Never allow orphaned tool responses without their corresponding tool calls
>  * - Remove older messages first when pruning is necessary
file: `core/llm/countTokens.ts`
>     // At this point make sure no latent tool response without corresponding call
>     while (historyWithTokens[0]?.role === "tool") {

### 14. technique: tokens for every model are counted with one fast local tokenizer and scaled by per-family safety multipliers (Claude 1.23, Gemini 1.18, Mistral 1.26) instead of loading each vendor tokenizer or calling a counting API
file: `core/llm/getAdjustedTokenCount.ts`
> // Importing a bunch of tokenizers can be very resource intensive (MB-scale per tokenizer)
> // Using token counting APIs (e.g. for anthropic) can be complicated and unreliable in many environments
> // So for now we will just use super fast gpt-tokenizer and apply safety buffers
file: `core/llm/getAdjustedTokenCount.ts`
> const ANTHROPIC_TOKEN_MULTIPLIER = 1.23;
> const GEMINI_TOKEN_MULTIPLIER = 1.18;
> const MISTRAL_TOKEN_MULTIPLIER = 1.26;

### 15. technique: autocomplete context is filled greedily from snippet sources in priority order (clipboard, recently opened files, visited ranges, edited ranges, git diff, then shuffled import/root-path snippets) into the prompt's token budget, skipping snippets already in the cursor window and files already added
file: `core/autocomplete/templating/filtering.ts`
>     (s) => s.content.trim() !== "" && !caretWindow.includes(s.content.trim()),
file: `core/autocomplete/templating/filtering.ts`
>       key: "diff",
>       enabledOrPriority: helper.options.experimental_includeDiff,
>       defaultPriority: 5,
>       snippets: payload.diffSnippets,
>       // TODO: diff is commonly too large, thus anything lower in priority is not included.
file: `core/autocomplete/templating/filtering.ts`
>         if (remainingTokenCount >= snippetSize) {
>           finalSnippets.push(snippet);

### 16. technique: rules marked alwaysApply false with no globs, and markdown skills, are not injected; a tool's description lists each one's name and description, and the agent calls the tool to load the full body
file: `core/tools/definitions/requestRule.ts`
>   // Must be explicitly false and no globs
>   const agentRequestedRules = rules.filter(
>     (rule) => rule.alwaysApply === false && !rule.globs,
>   );
file: `core/tools/definitions/requestRule.ts`
>     "Use this tool to retrieve additional 'rules' that contain more context/instructions based on their descriptions. Available rules:\n";
file: `core/tools/definitions/readSkill.ts`
> Use this tool to read the content of a skill by its name. Skills contain detailed instructions for specific tasks. The skill name should match one of the available skills listed below: 

### 17. instance: IDE plan mode filters built-in tools to read-only but passes every MCP tool through and relies on the system prompt to keep the model from writing (unmeasured)
file: `core/llm/defaultSystemMessages.ts`
> // The note about read-only tools is for MCP servers
> // For now, all MCP tools are included so model can decide if they are read-only
file: `core/llm/defaultSystemMessages.ts`
>   Only use read-only tools. Do not use any tools that would write to non-temporary files.
file: `docs/ide-extensions/plan/how-it-works.mdx`
>   While Plan mode restricts built-in tools to read-only operations, MCP tools
>   are not filtered by Continue. Some MCP tools may have write capabilities that
>   could modify your system or external services. Always verify what actions your

### 18. instance: a PR check agent keeps AGENTS.md/CLAUDE.md "intent layer" files in sync with code changes, updating leaf files first and placing each fact at the shallowest node that covers all the relevant code (unmeasured)
file: `.continue/checks/update-agents-md.md`
> If updates are needed, work leaf-first (most specific nodes first, then ancestors):
file: `.continue/checks/update-agents-md.md`
> 4. Use the LCA principle: place facts at the shallowest node that covers all relevant code
file: `.continue/checks/update-agents-md.md`
> - **Non-duplication**: Don't repeat what's in child nodes or code comments

### 19. technique: a server-mode agent that is resumed by re-running the same entrypoint reloads its session by id and queues the initial prompt only when the history holds no non-system messages, so resume does not resend the first prompt
file: `extensions/cli/src/commands/serve.ts`
>   // If there are any non-system messages, we already have conversation context
>   const hasConversation = history.some(
>     (item) => item.message.role !== "system",
>   );
>   return !hasConversation;
file: `extensions/cli/src/commands/devbox-entrypoint.md`
> - **Session reuse:** `serve` now calls `loadOrCreateSessionById` when `--id` is provided so the same session file is reused instead of generating a new UUID. This keeps chat history intact across suspend/resume.

### 20. instance: project rules aimed at agent failure modes: do not add unrequested features, do not agree by reflex when challenged, and on vague requests either ask or explore with grep/glob tools first (unmeasured)
file: `.continue/rules/overeager.md`
> Avoid over-eagerly adding new features. You should solve the problem at hand and then can propose further work.
file: `.continue/rules/personality.md`
> When the user challenges your output or asks a question, don't be overly-amiable (e.g. responding "You're right" all the time). Focus on correctness and be willing to tell the user they are wrong.
file: `.continue/rules/navigating-responses.md`
> - In Agent mode, use tools to discover more information, starting with the glob/grep tools if available.

### 21. instance: next-edit prediction sends the model an editable range of ±5 lines around the cursor plus the user's most recent edit as a unified diff, and replaces the range with the model's rewrite (unmeasured)
file: `core/nextEdit/README.md`
>   - We define an editable range, ±5 lines from the current cursor position.
>   - User's most recent edit is captured as a unified diff. (this is currently buggy)
>   - This is sent to the model, which returns a new editable range with next edit predictions.
