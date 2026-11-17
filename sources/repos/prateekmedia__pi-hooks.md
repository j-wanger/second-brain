---
repo: prateekmedia__pi-hooks
url: https://github.com/prateekmedia/pi-hooks
commit: 5590a3bacbbdd055fb49d2ca031abe2c9f3e6c25
studied: 2026-11-16
files_read: [README.md, checkpoint/README.md, checkpoint/checkpoint.ts, checkpoint/checkpoint-core.ts, lsp/README.md, lsp/lsp.ts, lsp/lsp-core.ts, permission/README.md, permission/permission.ts, permission/permission-core.ts, ralph-loop/README.md, ralph-loop/ralph-loop.ts, ralph-loop/agents.ts, repeat/README.md, token-rate/README.md]
---
A set of extensions (hooks and tools) for the pi coding agent: per-turn git checkpoints, LSP diagnostics fed back to the agent, a tiered bash permission classifier, and a "Ralph" loop that reruns subagents until a shell condition stops printing true.

## Items

### 1. technique: Snapshot the whole worktree at every turn start into a temporary git index and store it as a ref under refs/pi-checkpoints, skipping untracked files over 10 MiB and untracked dirs with 200+ files, so code can be restored alongside conversation forks.
file: `checkpoint/checkpoint.ts`
>   pi.on("turn_start", async (event: any, ctx: ExtensionContext) => {
file: `checkpoint/checkpoint-core.ts`
> export const REF_BASE = "refs/pi-checkpoints";
> 
> /** Maximum size for untracked files to be included in snapshot (10 MiB) */
> export const MAX_UNTRACKED_FILE_SIZE = 10 * 1024 * 1024; // 10 MiB
> 
> /** Maximum number of files in an untracked directory to be included in snapshot */
> export const MAX_UNTRACKED_DIR_FILES = 200;
file: `checkpoint/checkpoint-core.ts`
>     const tmpEnv = { ...process.env, GIT_INDEX_FILE: tmpIndex };
file: `checkpoint/README.md`
> - Creates a "before restore" checkpoint automatically to avoid losing current work
> - Offers restore options: files + conversation, conversation only, or files only

### 2. technique: Compiler/LSP feedback injected into the agent loop two ways: per write/edit the diagnostics are appended to the tool result; by default they are batched at agent end over touched files and sent as a follow-up message that triggers a new turn, skipped on aborted runs.
file: `lsp/lsp.ts`
>         if (outputs.length) {
>           pi.sendMessage({
>             customType: "lsp-diagnostics",
>             content: outputs.join("\n"),
>             display: true,
>           }, {
>             triggerTurn: true,
>             deliverAs: "followUp",
>           });
file: `lsp/lsp.ts`
>     const includeWarnings = event.toolName === "write";
>     const output = await collectDiagnostics(absPath, ctx, includeWarnings, false);
>     if (!output) return;
> 
>     return { content: [...event.content, { type: "text" as const, text: output }] as Array<{ type: "text"; text: string }> };
file: `lsp/lsp.ts`
>       if (agentWasAborted(event)) {
>         // Don't run diagnostics on aborted/error runs.

### 3. technique: Bound the language-server side cost: at most 30 open files per server with LRU eviction, idle files closed after 60 s, all servers shut down after 2 minutes of post-agent inactivity and restarted lazily.
file: `lsp/lsp-core.ts`
> const MAX_OPEN_FILES = 30;
> const IDLE_TIMEOUT_MS = 60_000;
file: `lsp/lsp.ts`
> const LSP_IDLE_SHUTDOWN_MS = 2 * 60 * 1000;
file: `lsp/README.md`
> 6. **Memory Management**: Keeps up to 30 files open per LSP server (LRU eviction), automatically closes idle files (> 60s), and shuts down all LSP servers after 2 minutes of post-agent inactivity (servers restart lazily when files are read again).

### 4. technique: Tiered bash permission classifier for agent tool calls: commands are normalized, then any command substitution, process substitution or pipe into an interpreter is forced to HIGH because embedded commands cannot be classified; the most restrictive segment wins.
file: `permission/permission-core.ts`
>   // If command contains shell tricks (command substitution, backticks, etc.),
>   // require HIGH level as we cannot reliably classify the embedded commands
>   if (parsed.hasShellTricks) {
>     return { level: "high", dangerous: false };
>   }
file: `permission/permission-core.ts`
>     // Check for piping to shell
>     if (i < parsed.segments.length - 1 && parsed.operators[i] === "|") {
>       const nextCmd = getCommandName(parsed.segments[i + 1]);
>       if (["bash", "sh", "zsh", "node", "python", "python3", "ruby", "perl"].includes(nextCmd)) {
>         maxLevel = "high";
>       }
>     }
file: `permission/README.md`
> The principle: **building/installing is MEDIUM, running code is HIGH**.

### 5. technique: In headless mode a denied command does not abort the run: the block reason returned to the agent states the current level, what that level allows, and the setting the user would need, so the agent can work around it or report.
file: `permission/permission.ts`
>       reason: `Blocked by permission (${state.currentLevel}). Command: ${command}
> Allowed at this level: ${LEVEL_ALLOWED_DESC[state.currentLevel]}
> User can re-run with: PI_PERMISSION_LEVEL=${requiredLevel} pi -p "..."`
file: `permission/README.md`
> The command is blocked but execution continues. The agent receives:

### 6. technique: Ralph loop as a tool: each iteration spawns a fresh pi subprocess (own context window, appended agent system prompt), chained steps pass prior output via a {previous} placeholder, and the loop continues only while a shell condition prints exactly "true".
file: `ralph-loop/ralph-loop.ts`
> 	const result = await pi.exec("bash", ["-lc", command], { cwd, signal });
> 	const stdout = (result.stdout || "").trim();
> 	const shouldContinue = stdout.toLowerCase() === "true";
file: `ralph-loop/ralph-loop.ts`
> 			const taskWithContext = step.task.replace(/\{previous\}/g, previousOutput);
file: `ralph-loop/ralph-loop.ts`
> 			const proc = spawn("pi", args, { cwd: cwd ?? defaultCwd, shell: false, stdio: ["pipe", "pipe", "pipe"], env });
file: `ralph-loop/agents.ts`
> You are a worker agent with full capabilities. You operate in an isolated context window to handle delegated tasks.
