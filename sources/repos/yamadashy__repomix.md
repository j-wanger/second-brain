---
repo: yamadashy__repomix
url: https://github.com/yamadashy/repomix
commit: d8717046df48707204f227b4c2ee3613887be6ee
studied: 2026-11-16
files_read: [README.md, src/core/output/outputSort.ts, src/core/output/outputStyleDecorate.ts, src/core/output/outputSplit.ts, src/core/file/truncateBase64.ts, src/core/treeSitter/parseFile.ts, src/mcp/tools/mcpToolRuntime.ts, src/mcp/tools/readRepomixOutputTool.ts, src/mcp/tools/grepRepomixOutputTool.ts, src/mcp/pathScope.ts, website/client/src/en/guide/mcp-server.md, website/client/src/en/guide/configuration.md, .agents/commands/code/review-loop.md, .agents/agents/reviewer-holistic.md, .agents/skills/contextual-commit/SKILL.md, .agents/skills/agent-carnet/SKILL.md]
---
Repomix packs a repository into one AI-readable file (XML, Markdown, plain or JSON) with token counts, optional Tree-sitter compression and secret scanning, and exposes the packing as an MCP server for agents.

## Items

### 1. technique: The packed context file describes its own processing to the model: a header lists which transforms were applied (comments removed, compressed, base64 truncated, security check disabled) plus usage guidelines.
file: `src/core/output/outputStyleDecorate.ts`
> export const generateSummaryUsageGuidelines = (config: RepomixConfigMerged, repositoryInstruction: string): string => {
>   return `
> - This file should be treated as read-only. Any changes should be made to the
>   original repository files, not this packed version.
file: `src/core/output/outputStyleDecorate.ts`
>   if (info.processing.compressed) {
>     notes.push('- Content has been compressed - code blocks are separated by ⋮---- delimiter');
>   }
>   if (info.processing.truncatedBase64) {
>     notes.push(
>       '- Long base64 data strings (e.g., data:image/png;base64,...) have been truncated to reduce token count',
>     );
>   }
>   if (!info.processing.securityCheckEnabled) {
>     notes.push('- Security check has been disabled - content may contain sensitive information');
>   }

### 2. technique: Files are ordered by git change count so the most-changed files land at the end of the packed context (default on, last 100 commits); falls back to unsorted when git is unavailable.
file: `src/core/output/outputSort.ts`
> const sortFilesByChangeCounts = (files: ProcessedFile[], fileChangeCounts: Record<string, number>): ProcessedFile[] => {
>   // Sort files by change count (files with more changes go to the bottom)
file: `website/client/src/en/guide/configuration.md`
> - `sortByChanges`: When true, files are sorted by the number of Git changes (commits that modified the file). Files with more changes appear at the bottom of the output. This helps prioritize more actively developed files. Default: `true`
> - `sortByChangesMaxCommits`: The maximum number of commits to analyze when counting file changes. Default: `100`

### 3. technique: Structural compression with Tree-sitter keeps signatures and drops bodies, chunks joined by a visible delimiter; best-effort, any parse failure falls back to uncompressed content. Docs claim ~70% token reduction with no stated setup.
file: `src/core/treeSitter/parseFile.ts`
> export const CHUNK_SEPARATOR = '⋮----';
>
> // Compression is best-effort: this function never throws. On any failure it
> // returns undefined so callers can fall back to the uncompressed content. This
> // matters because tree-sitter runs on WASM, where a pathological file can
> // trigger a runtime abort; without this, a single bad file would crash the
> // whole pack. The success path is fully wrapped so a partially-built result is
> // never returned on error.
file: `website/client/src/en/guide/mcp-server.md`
> | `compress` | No | `false` | Enable Tree-sitter compression to extract essential code signatures and structure while removing implementation details. Reduces token usage by ~70% while preserving semantic meaning. Generally not needed since `grep_repomix_output` allows incremental content retrieval. |

### 4. technique: The MCP pack tool returns metrics, top files and an output id rather than the content; the agent then greps or reads line ranges of the packed file by id, and is told to tighten filters if tokens are high.
file: `src/mcp/tools/mcpToolRuntime.ts`
> 🎉 Successfully packed codebase!\nPlease review the metrics below and consider adjusting compress/includePatterns/ignorePatterns if the token count is too high and you need to reduce it before reading the file content.
file: `src/mcp/tools/readRepomixOutputTool.ts`
>         'Read the contents of a Repomix-generated output file. Supports partial reading with line range specification for large files. This tool is designed for environments where direct file system access is limited (e.g., web-based environments, sandboxed applications). For direct file system access, use standard file operations.',
file: `src/mcp/tools/grepRepomixOutputTool.ts`
>         'Search for patterns in a Repomix output file using grep-like functionality with JavaScript RegExp syntax. Returns matching lines with optional context lines around matches.',

### 5. technique: Long base64 blobs are cut to a 32-character preview before entering the context (data URIs at 40+ chars, standalone runs at 256+ chars).
file: `src/core/file/truncateBase64.ts`
> const MIN_BASE64_LENGTH_DATA_URI = 40;
> const MIN_BASE64_LENGTH_STANDALONE = 256;
> const TRUNCATION_LENGTH = 32;

### 6. technique: Output too large for one file is split by top-level directory groups, measured by exact render; a group that does not fit alone is re-split one directory level deeper, down to single files.
file: `src/core/output/outputSplit.ts`
> // Re-partition an oversized group one directory level deeper. A group keyed by 'src'
> // becomes groups keyed by 'src/a', 'src/b', 'src/file.ts', and so on. Returns null when
> // the group can no longer be divided (a single file, which cannot be split across parts).
file: `src/core/output/outputSplit.ts`
>   // For non-first chunks, disable git diffs/logs to avoid repeating large sections.

### 7. technique: Sandboxed MCP tools never forward error.message to the agent (only a whitelisted reason plus the agent's own input), and paths are rejected if absolute, home-relative or containing "..", with realpath catching symlink escapes.
file: `src/mcp/tools/mcpToolRuntime.ts`
>  * The single boundary for turning a caught error into a SANDBOX tool response. The
>  * message is built ONLY from a whitelisted reason ({@link sandboxErrorReason}) plus
>  * the agent's OWN input (`subject`, e.g. the relative path or outputId it supplied) —
>  * error.message is never forwarded — so no host path can reach the agent by
>  * construction.
file: `src/mcp/pathScope.ts`
>  * Rejected: absolute paths ("/x", "C:\x", "\x", UNC), "~" home refs, and any
>  * ".." traversal segment (either separator). Symlink escapes are caught via
>  * realpath. Returns the resolved absolute path (realpath when the target exists).

### 8. technique: Output files attached from untrusted paths are flagged at registration and secret-scanned every time their content is served, not once at pack time.
file: `src/mcp/tools/readRepomixOutputTool.ts`
>         // For files attached from an untrusted path, scan for secrets before serving
>         // any content. This detects recognized secret formats in the content; it does

### 9. instance: Review loop with six parallel specialist reviewer agents told not to pre-filter; the orchestrator triages by severity and confidence, fixes only clear defects, re-reviews only changed lines, max 3 iterations. (unmeasured)
file: `.agents/commands/code/review-loop.md`
> 2. **Triage** — The agents do not pre-filter: they report everything with a severity and a confidence level, and **you are the filter**. Keep only what you also deem noteworthy, dropping the low-confidence or low-severity ones unless you can confirm them against the code yourself. Classify each survivor as **Fix** (clear defects, must fix) or **Skip** (style, nitpicks, scope creep). Show a brief table before changing anything.
file: `.agents/agents/reviewer-holistic.md`
> Do not pre-filter borderline findings -- the orchestrator triages your report and drops what it disagrees with, so a finding you suppress is lost while one it rejects costs a line.

### 10. instance: Session reasoning (intent, decisions, constraints) is persisted as typed action lines in commit bodies so it survives the session. (unmeasured)
file: `.agents/skills/contextual-commit/SKILL.md`
> Standard commits preserve WHAT changed. The diff shows that too. What gets lost is WHY — what the user asked for, what alternatives were considered, what constraints shaped the implementation, what was learned along the way. This context evaporates when the session ends. You prevent that.

### 11. instance: Agent notebook memory with use-based decay: notes live 30 days, the lifespan resets when read or applied, and an explicit "used" call is a stronger signal than a read. (unmeasured)
file: `.agents/skills/agent-carnet/SKILL.md`
> A tiny CLI that gives you a shared markdown notebook on disk under `.carnet/<category>/<slug>.md`. Notes have a 30-day default lifespan that resets every time they are read or applied; useful ones survive, stale ones drift to `.trash/` automatically.
