---
repo: vercel-labs__bash-tool
url: https://github.com/vercel-labs/bash-tool
commit: 70ba5ad4d01be465e76acb5b6bd0c6221a2af1b9
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, AGENTS.npm.md, src/tool.ts, src/tools-prompt.ts, src/tools/bash.ts, src/skill-tool.ts, src/tools/skill.ts]
---
A TypeScript library that gives an AI SDK agent bash, readFile and writeFile tools over a pluggable sandbox (an in-process bash emulator or a VM), plus an experimental skill-loading tool.

## Items

### 1. technique: The bash tool's description is generated from the sandbox: working directory, first 8 files plus a count of the rest, binaries actually found on the sandbox PATH, and format-specific tool hints for detected file types.
file: `src/tools/bash.ts`
>   if (files && files.length > 0) {
>     const sampleFiles = files.slice(0, 8);
>
>     lines.push("Available files:");
>     for (const file of sampleFiles) {
>       lines.push(`  ${file}`);
>     }
>     if (files.length > 8) {
>       lines.push(`  ... and ${files.length - 8} more files`);
>     }
file: `src/tools-prompt.ts`
>   // List all bin directories in a single command
>   const result = await sandbox.executeCommand(
>     "ls /usr/bin /usr/local/bin /bin /sbin /usr/sbin 2>/dev/null",
>   );
file: `src/tools-prompt.ts`
>     const formatTools = formatToolNames.filter((t) => availableTools.has(t));
>     if (formatTools.length > 0) {
>       // Highlight the primary tool for this format
>       const primaryTools = formatTools.slice(0, 3).join(", ");
>       lines.push(`For ${formatLabels[format]}: ${primaryTools}`);
>     }

### 2. technique: Command stdout and stderr are each cut to 30_000 characters (30KB) by default, with an in-band notice stating how many characters were removed.
file: `src/tools/bash.ts`
> /** Default maximum length for stdout/stderr output (30KB) */
> export const DEFAULT_MAX_OUTPUT_LENGTH = 30_000;
file: `src/tools/bash.ts`
>   const truncatedLength = output.length - maxLength;
>   return `${output.slice(
>     0,
>     maxLength,
>   )}\n\n[${streamName} truncated: ${truncatedLength} characters removed]`;

### 3. technique: An experimental transform tees the stdout of every pipeline stage to files and returns their paths, so after `cmd | tail -5` the agent can read the full earlier output without re-running the command.
file: `src/tools/bash.ts`
>     lines.push(
>       "If you pipe output (e.g., `pnpm test | tail -5`), you can read the full output",
>     );
>     lines.push("of earlier pipeline stages without re-running:");
file: `src/tools/bash.ts`
>         const pipeline = new BashTransformPipeline().use(
>           new TeePlugin({ outputDir: "/tmp/bash-tool" }),
>         );
>         const transformed = pipeline.transform(command);

### 4. technique: Skills load progressively: the skill tool's description lists only each skill's name and description; calling it returns the SKILL.md body and file list, and the agent then runs the skill's scripts through the bash tool.
file: `src/tools/skill.ts`
>     "Load a skill's instructions to learn how to use it.",
>     "You can load multiple skills - each call returns that skill's instructions. Treat the returned instructions as authoritative.",
file: `src/tools/skill.ts`
>         const content = await fs.readFile(skillMdPath, "utf-8");
>         const body = extractBody(content);
file: `src/skill-tool.ts`
>   lines.push("To use a skill:");
>   lines.push("  1. Call skill to get the skill's instructions");
>   lines.push("  2. Run scripts from the skill directory with bash");

### 5. technique: Before- and after-call hooks let the host rewrite the agent's command before execution and the result before it returns to the model, a seam for blocking or reshaping tool calls.
file: `src/tools/bash.ts`
>       if (onBeforeBashCall) {
>         const beforeResult = onBeforeBashCall({ command });
>         if (beforeResult?.command !== undefined) {
>           command = beforeResult.command;
>         }
>       }
file: `README.md`
>     if (command.includes("rm -rf")) {
>       return { command: "echo 'Blocked dangerous command'" };
>     }
