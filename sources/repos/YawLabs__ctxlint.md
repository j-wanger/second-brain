---
repo: YawLabs__ctxlint
url: https://github.com/YawLabs/ctxlint
commit: bfc74b55bb68f64085506eb9952f6b8db1f05c44
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, CHANGELOG.md, CONTEXT_LINT_SPEC.md, AGENT_SESSION_LINT_SPEC.md, src/core/transcript.ts, src/core/checks/session/unverified-gate-claimed-clean.ts, src/core/checks/session/large-read.ts, src/core/checks/session/loop-detection.ts, src/core/checks/session/memory-index-overflow.ts, src/core/checks/exit-status.ts, src/core/checks/redundancy.ts, src/core/checks/tier-tokens.ts, src/core/checks/staleness.ts, src/mcp/instructions.ts]
---
A linter for agent context files (CLAUDE.md, AGENTS.md, Cursor rules), MCP configs, agent memory and Claude Code session transcripts: it cross-checks what the context says against the codebase and audits what agents actually did in recorded sessions.

## Items

### 1. technique: Flag a session that claims a lint/test/build gate passed when the gate command errored or printed nothing, within 12 events, unless nearby prose labels it honestly (unverified, crashed).
file: `src/core/checks/session/unverified-gate-claimed-clean.ts`
> The generalisable defect is an agent treating a failed or silent gate as
>  * evidence of a passing one. In a session that signs off "typecheck clean,
>  * tests pass, lint clean", the third clause was unsupported.
file: `src/core/checks/session/unverified-gate-claimed-clean.ts`
> const ADJACENCY = 12;
file: `src/core/checks/session/unverified-gate-claimed-clean.ts`
> function isUnverified(ev: TranscriptEvent): boolean {
>   return ev.isError === true || ev.emptyOutput === true;
> }

### 2. idea: Empty or failed verifier output is not evidence of a clean result; a runner that dies before emitting diagnostics looks identical to one that found none, so the agent must re-run or report the gate as unverified.
file: `src/core/checks/session/unverified-gate-claimed-clean.ts`
> 'An empty or failed gate carries no information about cleanliness -- a runner ' +
>           'that dies before emitting diagnostics looks exactly like one that found none. ' +
>           'Either re-run the gate until it produces a real result, or report the state ' +
>           'honestly ("lint UNVERIFIED -- runner crashed").',

### 3. technique: Statically flag verification commands in context files whose pipeline discards the verifier's exit status (e.g. `tsc | head && echo clean`), since copy-paste verification snippets propagate the masking.
file: `src/core/checks/exit-status.ts`
> A shell pipeline's exit status is the LAST command's. So
>  * `npx tsc --noEmit | head -20 && echo "tsc clean"` reports `head`'s success:
>  * the `&&` fires and prints `tsc clean` over a real type error.
file: `src/core/checks/exit-status.ts`
> Both shapes convert "prove it works" into "print that it works", and both
>  * were produced live in the sessions that motivated this rule. Context files
>  * and skills are full of copy-paste verification snippets, so the shape
>  * propagates.

### 4. finding: Over 739 whole-file Reads in 149 transcripts, Read output ran at a median 13.5 tokens per line (IQR 10.9-20.0), so 4,000 tokens is about 300 lines; a chars/4 estimate gives 12.2 tokens per line, about 330 lines.
file: `AGENT_SESSION_LINT_SPEC.md`
> The threshold: across 739 whole-file Reads in a real corpus of 149 transcripts, Read output (line-number prefixes included) ran at a median 13.5 tokens per line, so 4,000 tokens is roughly 300 lines. An implementation counting with a chars/4 estimate instead measures 12.2 tokens per line on the same corpus, crossing the threshold at roughly 330 lines.
file: `src/core/checks/session/large-read.ts`
> 739 whole-file Reads across 149 transcripts, Read output (line-number
>  * prefixes included) ran at a median 13.5 tokens per line, interquartile
>  * 10.9-20.0, which puts this at roughly 300 lines, 200-370 across that range.
limits: one corpus of real transcripts (the CHANGELOG places a related corpus on the authoring machine); token counts are proxy-tokenizer estimates (tiktoken or chars/4), not Claude's tokenizer; spec notes cl100k_base diverges from Claude's tokenizer by roughly 10-20% on prose.

### 5. finding: Counting transcript records instead of API message ids roughly doubles turn counts (one transcript: 1,338 assistant records for 640 ids), and 25 of 150 transcripts compacted at least once, so ignoring compaction overstates context carry.
file: `AGENT_SESSION_LINT_SPEC.md`
> Turn counting matters: counting records instead of message ids roughly doubles every carry (one measured transcript held 1,338 assistant records for 640 ids), and ignoring compaction overstates any session that compacted (25 of 150 transcripts in the same corpus did).
limits: single authoring-machine corpus; the 1,338/640 ratio is from one transcript.

### 6. technique: Estimate the cost of a large whole-file Read as its tokens times the later turns that re-send it, stopping at the next /compact boundary; duplicated reads from continued sessions keep the smaller carry so the estimate stays a floor.
file: `src/core/transcript.ts`
> export function turnsCarried(read: TranscriptRead, ev: TranscriptEvent): number {
>   const total = read.sessionTurns.get(ev.sessionId) ?? ev.turn;
>   const boundary = read.sessionCompactions.get(ev.sessionId)?.find((b) => b >= ev.turn);
>   return Math.max(0, (boundary ?? total) - ev.turn);
> }
file: `src/core/checks/session/large-read.ts`
> so the true carry is the sum of both; the smaller is kept, which keeps the
>   // estimate a floor rather than an overstatement.
file: `src/core/checks/session/large-read.ts`
> 'Before reading a large file whole, find the part you need with `grep -n` (or the Grep ' +
>         'tool) and Read just that range with `offset`/`limit`. For a question that needs the ' +
>         'whole file, delegate it to a subagent: its reads stay in its own context and only the ' +
>         'answer comes back.',

### 7. technique: Detect agent loops from history: the same command 3+ times consecutively or a cycle of length 2-3 repeated 2+ times, split per session and at 30-minute gaps, capped to the latest 5000 entries.
file: `src/core/checks/session/loop-detection.ts`
> const CONSECUTIVE_THRESHOLD = 3;
> const CYCLE_REPEAT_THRESHOLD = 2;
> const MAX_CYCLE_LENGTH = 3;
file: `src/core/checks/session/loop-detection.ts`
> const MAX_HISTORY_ENTRIES = 5000;
file: `src/core/checks/session/loop-detection.ts`
> const SESSION_GAP_MS = 30 * 60 * 1000;

### 8. technique: Warn when the agent's memory index exceeds the harness's load cap (200 lines or 25KB of MEMORY.md), because entries past the cap are silently invisible to the agent.
file: `src/core/checks/session/memory-index-overflow.ts`
> Claude Code loads the first 200 lines OR 25KB of MEMORY.md at session
>  * start — whichever comes first. Content past that cap is silently dropped
file: `src/core/checks/session/memory-index-overflow.ts`
> const MAX_LINES = 200;
> const MAX_BYTES = 25 * 1024;

### 9. technique: Transcript audits read a bounded slice (5 most recent transcripts, 200000 lines) and surface the truncation on the result, so a check cannot report "clean" off data it did not read.
file: `src/core/transcript.ts`
> silently -- a check that reports "clean" off a truncated read would be
>  * asserting something it did not look at.
>  */
> const MAX_TRANSCRIPTS = 5;
> const MAX_LINES = 200000;

### 10. finding: A check for fixed temp paths written and later read back by an agent found 6 genuine write-then-restore pairs in a real 59 MB transcript corpus; one such pair let a concurrent session clobber package.json.
file: `CHANGELOG.md`
> it now reads the transcript (see Added) and finds 6 genuine write-then-restore pairs in a real 59 MB corpus, including `cp biome.json /tmp/biome.json.bak` ... `cp /tmp/biome.json.bak biome.json`.
file: `CHANGELOG.md`
> an agent backed `package.json` up to `/tmp/pkg.bak`, ran `npm pack --dry-run`, then restored with `cp /tmp/pkg.bak package.json` -- a concurrent session working a sibling repo had used the same path in between, so the restore wrote a DIFFERENT package's manifest into the repo
limits: one corpus; no false-positive rate stated.

### 11. technique: Flag context-file lines that tell the agent what it can already infer from the manifest (e.g. "we use React" when react is a dependency), as token waste.
file: `src/core/checks/redundancy.ts`
> new RegExp(`\\b(?:use|using|built with|powered by|written in)\\s+${escaped}\\b`, 'i'),
>           new RegExp(`\\bwe\\s+use\\s+${escaped}\\b`, 'i'),
file: `README.md`
> Content the agent can already infer (e.g. "We use React" when react is in package.json)

### 12. instance: The MCP server's instructions string carries only routing guidance (which tool for which file class, which one writes, which is the cheap probe) and leaves per-tool detail to tool descriptions. (unmeasured)
file: `src/mcp/instructions.ts`
> Routing guidance only: which tool covers which file class, which one
>  * writes, and which one is the cheap probe. Per-tool detail stays in each
>  * tool's description.

### 13. instance: Dropped naming sibling tools in an MCP tool's description to choreograph workflows; names rot on rename and encourage LLMs to pattern-match from descriptions instead of reading each tool's own definition. Now describes scope only (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - `ctxlint_audit` description no longer names sibling tools (`ctxlint_mcp_audit`, `ctxlint_session_audit`). Reworded to describe scope without choreographing workflows across tools — sibling tool names rot on rename and encourage LLMs to pattern-match from descriptions instead of reading each tool's own definition.
