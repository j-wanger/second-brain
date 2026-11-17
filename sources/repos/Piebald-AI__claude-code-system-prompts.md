---
repo: Piebald-AI__claude-code-system-prompts
url: https://github.com/Piebald-AI/claude-code-system-prompts
commit: 5e68ad4b3b414e25da9353c81fb5f4ff78ee6a17
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, system-prompts/system-prompt-subagent-delegation-cost-guidance.md, system-prompts/system-prompt-writing-subagent-prompts.md, system-prompts/system-prompt-compaction-omitted-tool-result-handling.md, system-prompts/agent-prompt-dream-memory-consolidation.md, system-prompts/system-reminder-memory-index-capacity-warning.md, system-prompts/system-reminder-memory-extraction-recent-context-only.md, system-prompts/system-reminder-mcp-output-truncation-warning.md, system-prompts/system-prompt-context-management-lean-rewrite.md, system-prompts/agent-prompt-code-review-part-5-recall-biased-verification-phase.md, system-prompts/system-reminder-read-truncation-retry-guidance.md, system-prompts/system-prompt-action-safety-and-truthful-reporting.md, system-prompts/agent-prompt-explore.md, system-prompts/agent-prompt-conversation-summarization.md, system-prompts/system-prompt-subagent-carried-user-consent-history.md]
---
A third-party archive of the 500+ prompt strings (system prompt pieces, tool descriptions, sub-agent and utility prompts, system reminders) extracted by script from Claude Code's compiled npm package, with token counts and a per-version changelog. There is no runtime code here, so the prompts are recorded as ideas or unmeasured instances, not techniques.

## Items

### 1. idea: Delegating to a fresh sub-agent loses detail at both handoffs, returns mistakes in a confident register, and tends to confirm a hypothesis it is handed; delegate review with the code, not your conclusion.
file: `system-prompts/system-prompt-subagent-delegation-cost-guidance.md`
> A fresh agent costs more than it looks. It knows only what you put in the prompt, and you see only the summary it sends back — both handoffs drop detail, and neither of you can tell what the other missed. You can't watch it work, only wait or cancel. Its mistakes come back in the same confident register as its findings, and an agent handed your hypothesis tends to return it confirmed.
file: `system-prompts/system-prompt-subagent-delegation-cost-guidance.md`
> Do the work yourself when it is a handful of tool calls or a lookup whose target you already know; don't delegate a check you could run inline. Delegate review only when you want a read that isn't anchored on yours — then give it the code, not your conclusion. Once you've delegated something, don't also run it yourself; wait for the result. When in doubt, don't spawn.

### 2. idea: Never delegate understanding: brief a sub-agent with goal, what is ruled out and exact paths; give lookups the exact command but investigations the question, since prescribed steps become dead weight when the premise is wrong.
file: `system-prompts/system-prompt-writing-subagent-prompts.md`
> - Lookups: hand over the exact command. Investigations: hand over the question — prescribed steps become dead weight when the premise is wrong.
file: `system-prompts/system-prompt-writing-subagent-prompts.md`
> **Never delegate understanding.** Don't write "based on your findings, fix the bug" or "based on the research, implement it." Those phrases push synthesis onto the agent instead of doing it yourself. Write prompts that prove you understood: include file paths, line numbers, what specifically to change.

### 3. instance: Compaction replaces oversized or cleared tool results with marker lines, and the summarizer is told to report only that the call ran and its output is unavailable, never to guess its content. (unmeasured)
file: `system-prompts/system-prompt-compaction-omitted-tool-result-handling.md`
> Of the line "[Old tool result content cleared]", report only that the call's output is not available. Each of these lines speaks only of the call whose result holds it. Do not guess at what a result held.

### 4. instance: Memory consolidation ("dream") keeps the index as one-line pointers (~150 chars, under a line cap and ~25KB), merges into topic files, converts relative dates to absolute, and deletes contradicted facts. (unmeasured)
file: `system-prompts/agent-prompt-dream-memory-consolidation.md`
> - Converting relative dates ("yesterday", "last week") to absolute dates so they remain interpretable after time passes
> - Deleting contradicted facts — if today's investigation disproves an old memory, fix it at the source
file: `system-prompts/agent-prompt-dream-memory-consolidation.md`
> Update `${INDEX_FILE}` so it stays under ${INDEX_MAX_LINES} lines AND under ~25KB. It's an **index**, not a dump — each entry should be one line under ~150 characters: `- [Title](file.md) — one-line hook`. Never write memory content directly into it.

### 5. instance: A memory index past its read limit is silently cut when loaded, so the write path warns the agent at once and asks it to compact the index below a target size. (unmeasured)
file: `system-prompts/system-reminder-memory-index-capacity-warning.md`
> is silently dropped each time the index is loaded — entries at the end are already invisible "+"to readers. Rewrite it":`The ${MEMORY_INDEX_METADATA.label} at ${MEMORY_INDEX_METADATA.displayPath} is ${CAPACITY_STATUS.sizeDesc}, approaching the ${CAPACITY_STATUS.capDesc} read limit. Compact it`} to under ${CAPACITY_STATUS.targetDesc} now: keep one line per entry, move detail into topic files, and merge or drop stale entries.

### 6. instance: The background memory-extraction agent may use only the last ~N messages and must not spend turns verifying them against the code. (unmeasured)
file: `system-prompts/system-reminder-memory-extraction-recent-context-only.md`
> You MUST only use content from the last ~${RECENT_MESSAGE_COUNT} messages to update your persistent memories. Do not waste any turns attempting to investigate or verify that content further — no grepping source files, no reading code to confirm a pattern exists, no git commands.

### 7. instance: Truncated tool output is announced in-context with a recovery path: paginate or filter if the server allows, otherwise tell the user results may be incomplete; truncated file reads must be retried in smaller chunks. (unmeasured)
file: `system-prompts/system-reminder-mcp-output-truncation-warning.md`
> The tool output was truncated. If this MCP server provides pagination or filtering tools, use them to retrieve specific portions of the data. If pagination is not available, inform the user that you are working with truncated output and results may be incomplete.
file: `system-prompts/system-reminder-read-truncation-retry-guidance.md`
> - If you receive truncation warnings when reading the file ("[N lines truncated]"), reduce the chunk size until you have read 100% of the content without truncation ***DO NOT PROCEED UNTIL YOU HAVE DONE THIS***.

### 8. instance: The model is told that automatic compaction handles long sessions, so it should not wrap up or hand off early out of a sense of having used many tokens. (unmeasured)
file: `system-prompts/system-prompt-context-management-lean-rewrite.md`
> You don't need to wrap up early, or hand off mid-task, or anything like that, even if you have a feeling that you have been running for a long time, have used a lot of tokens, or are within a large context window.

### 9. instance: A recall-biased code-review verifier keeps realistic uncertain findings as PLAUSIBLE and refutes only with evidence constructible from the code (quoted line, invariant, existing guard). (unmeasured)
file: `system-prompts/agent-prompt-code-review-part-5-recall-biased-verification-phase.md`
> **REFUTED** only when constructible from the code: factually wrong (quote the
> actual line); provably impossible (type/constant/invariant — show it); already
> handled in this diff (cite the guard); or pure style with no observable effect.

### 10. instance: When parent-session user turns are carried into a sub-agent, a bare yes/no answers only the assistant message just before it, and a trimmed-history marker warns that standing instructions may be missing. (unmeasured)
file: `system-prompts/system-prompt-subagent-carried-user-consent-history.md`
> a bare yes/no among them answers only the assistant message shown directly before it (nothing, when none is shown) and never confirms an action or claim the delegating prompt introduces. A harness `{"${OMITTED_HISTORY_FIELD}":…}` line among those carried turns marks where earlier ones were trimmed for length — standing instructions may be missing there, so treat the carried record as partial.
