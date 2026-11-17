---
repo: Aaronontheweb__dotnet-slopwatch
url: https://github.com/Aaronontheweb/dotnet-slopwatch
commit: ff94d2a2ce7e2853430ef854e7fcd186e64e9ba7
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, docs/slop-patterns.md, docs/SUPPRESSION.md, src/Slopwatch.Cmd/Commands/AnalyzeCommand.cs, src/Slopwatch/Detection/Rules/TimeoutJigglingRule.cs, src/Slopwatch/Suppression/InlineCommentSuppression.cs, src/Slopwatch/Baseline/BaselineFile.cs]
---
A .NET static checker, run as a Claude Code post-edit hook or in CI, that flags coding-agent "reward hacking" shortcuts such as skipped tests, suppressed warnings, empty catch blocks and added sleeps.

## Items

### 1. technique: A post-edit hook analyzes only git-dirty files and, on any warning-or-worse violation, writes a remediation message to stderr and exits 2 so the agent's edit is blocked and it sees why.
file: `src/Slopwatch.Cmd/Commands/AnalyzeCommand.cs`
> // In hook mode, only analyze dirty files from git status (much faster)
file: `src/Slopwatch.Cmd/Commands/AnalyzeCommand.cs`
> await Console.Error.WriteLineAsync("=== REQUIRED ACTION ===");
>         await Console.Error.WriteLineAsync("You MUST fix these violations before proceeding. Do NOT:");
>         await Console.Error.WriteLineAsync("  - Ignore this warning and continue with other tasks");
>         await Console.Error.WriteLineAsync("  - Add more suppressions to hide the problem");
>         await Console.Error.WriteLineAsync("  - Disable tests, warnings, or error checking");
file: `README.md`
> - Exits with code 2 on failure (blocking the edit)

### 2. technique: Detect agent reward hacking with static rules over the diff: disabled tests, warning suppression, empty catches, delays in tests, project-level warning relaxations, and dependency-version overrides.
file: `README.md`
> | SW001 | Error | Disabled tests via Skip, Ignore, or #if false |
> | SW002 | Warning | Warning suppression via pragma or SuppressMessage |
> | SW003 | Error | Empty catch blocks that swallow exceptions |
> | SW004 | Warning | Arbitrary delays in test code (Task.Delay, Thread.Sleep) |
file: `docs/slop-patterns.md`
> **Why LLMs Do This**: Disabling a failing test immediately satisfies the "all tests passing" reward signal without requiring the LLM to understand or fix the actual problem. This is one of the most direct forms of reward hacking.

### 3. technique: A committed baseline of hashed (rule, path, code snippet) detections lets the check flag only newly introduced shortcuts on legacy code.
file: `src/Slopwatch/Baseline/BaselineFile.cs`
> var hash = BaselineEntry.ComputeHash(ruleId, relativePath, codeSnippet);
file: `README.md`
> The baseline approach ensures slopwatch catches **new** slop being introduced without flagging legacy code.

### 4. technique: Inline suppressions are honored only with a justification of at least 20 characters, so an agent cannot silence the checker with a bare ignore comment.
file: `src/Slopwatch/Suppression/InlineCommentSuppression.cs`
> private const int MinJustificationLength = 20;
