---
repo: HKUDS__nanobot
url: https://github.com/HKUDS/nanobot
commit: 62c2ed4e7edb2ecd6b62656026f557e09b245e6d
studied: 2026-11-16
files_read: [README.md, AGENTS.md, .agent/gotchas.md, docs/architecture.md, docs/memory.md, nanobot/templates/agent/dream.md, nanobot/templates/agent/consolidator_archive.md, nanobot/templates/agent/evaluator.md, nanobot/templates/agent/goal_runtime.md, nanobot/templates/agent/tool_contract.md, nanobot/templates/agent/subagent_system.md, nanobot/templates/agent/_snippets/untrusted_content.md, nanobot/utils/runtime.py, nanobot/utils/helpers.py, nanobot/utils/evaluator.py, nanobot/agent/context_governance.py, nanobot/agent/memory.py, nanobot/config/schema.py]
---
A lightweight personal agent runtime (chat channels, WebUI, tools, MCP, cron) with layered memory: session history is compacted into a JSONL archive, and a scheduled "Dream" pass consolidates it into versioned Markdown memory files. No measured results are reported.

## Items

### 1. technique: Two-stage memory: a consolidator compacts long sessions into tagged checkpoint lines appended to history.jsonl; a scheduled Dream pass reads new entries plus SOUL.md/USER.md/MEMORY.md and makes surgical edits, each change committed to git so it can be inspected and restored.
file: `docs/memory.md`
> When a conversation grows large, nanobot summarizes the conversation covered by compaction and appends the result to `memory/history.jsonl`. The model continues with the summary and any messages after it.
file: `docs/memory.md`
> Then it edits the long-term files surgically in a single pass — not by rewriting everything, but by making the smallest honest change that keeps memory coherent.
file: `docs/memory.md`
> After Dream changes long-term memory files, nanobot can record that change with `GitStore`.

### 2. technique: The compaction prompt keeps a working-state handoff (objective, status, blockers, next action, exact identifiers) and admits other facts only if they pass four SNIP tests (Signal, Novel, Important, Persistent for at least two weeks), tagging each with a retention class.
file: `nanobot/templates/agent/consolidator_archive.md`
> Always retain a compact working-state handoff:
> - active objective
> - current status
> - completed results that constrain later work
> - unresolved blockers
> - next action
> - exact identifiers needed for that action
file: `nanobot/templates/agent/consolidator_archive.md`
> For other facts, retain a candidate only when it meets all four SNIP criteria:
> - Signal: remembering it saves the user from repeating it
> - Novel: it adds a distinct fact to this checkpoint
> - Important: losing it would cause rework or discard a preference or rule
> - Persistent: it is expected to remain useful for at least two weeks

### 3. technique: Retention tags drive memory consolidation: [correction] replaces the older fact in place, [permanent] is kept regardless of age, [durable] until superseded, [ephemeral] archived after 30 days; each fact goes to one canonical file, and a workflow becomes a skill only after it has appeared at least twice.
file: `nanobot/templates/agent/dream.md`
> - [correction]: replace the older conflicting fact in place.
> - [permanent]: retain preferences, personality traits, stable identity facts, and current behavior rules regardless of age, unless explicitly corrected.
> - [durable]: retain active project context while true. Keep architecture decisions until superseded; update changed infrastructure and remove abandoned integrations.
> - [ephemeral]: retain only active or recently useful details. Keep current and next sprint goals; archive completed milestones after 30 days.
file: `nanobot/templates/agent/dream.md`
> Create a skill only when a workflow has appeared at least twice, has concrete repeatable steps, and warrants its own instruction set.
file: `nanobot/templates/agent/dream.md`
> Summarize only edits confirmed by successful tool results and report unresolved failures plainly.

### 4. technique: Tool results longer than max_tool_result_chars (default 16_000 chars) are written to a per-session file and replaced in context by a reference with the full path plus a head-and-tail preview.
file: `nanobot/config/schema.py`
> max_tool_result_chars: int = 16_000
file: `nanobot/utils/helpers.py`
> path = bucket / f"{safe_filename(tool_call_id)}.txt"
>     if not path.exists():
>         _write_text_atomic(path, content)
file: `nanobot/utils/helpers.py`
> tail_chars = min(1200, max(0, (available - len(separator)) // 4))
>     if tail_chars:
>         head_chars = available - tail_chars - len(separator)
>         preview = content[:head_chars] + separator + content[-tail_chars:]

### 5. technique: When new file reads overflow the context budget, the largest unread read_file results are replaced one by one with an error telling the model to read a smaller range, and that same error is saved for replay so later turns never restore content the model never saw.
file: `nanobot/agent/context_governance.py`
> "Error: read_file result was not sent because the combined request exceeds "
>             "the context budget. No file was modified by this recovery. Read one file at a time "
>             "with a smaller offset/limit range; for large single-line JSON, use exec "
>             "to select only the needed records or fields."
file: `nanobot/agent/context_governance.py`
> # Only unread results can change. Record the same text for replay,
>                 # so a later turn does not restore content the model never received.

### 6. technique: Loop guards: an identical external lookup is blocked after 2 repeats with "use the results you already have", and repeated attempts on the same outside-workspace target escalate to a hard "stop retrying" message naming the bypass tricks that will not work.
file: `nanobot/utils/runtime.py`
> _MAX_REPEAT_EXTERNAL_LOOKUPS = 2
file: `nanobot/utils/runtime.py`
> "Error: repeated external lookup blocked. "
>         "Use the results you already have to answer, or try a meaningfully different source."
file: `nanobot/utils/runtime.py`
> "Error: refusing repeated workspace-bypass attempts.\n"

### 7. technique: When the tool-call budget is exhausted, the runtime makes one more no-tools request asking for a final answer that must not claim completion without evidence and must state what was done and what remains.
file: `nanobot/utils/runtime.py`
> "The tool-call budget for this turn is exhausted. Based only on the "
>     "conversation and tool results above, provide a concise final response to "
>     "the user. Do not call or request tools. Do not claim the task is complete "
>     "unless the evidence above clearly shows it is complete. State what was "
>     "done, what remains, and the best next step if anything is incomplete."

### 8. technique: Transcript repair before each request: assistant tool calls with no matching result get a synthetic "unavailable" tool result inserted, and compaction placeholder assistant messages are stripped because they make the model retry failed tool calls.
file: `nanobot/agent/context_governance.py`
> BACKFILL_CONTENT = "[Tool result unavailable — call was interrupted or lost]"
file: `nanobot/agent/context_governance.py`
> Messages like ``[Previous assistant message omitted.]`` carry no useful
>         context for the model and can cause it to repeatedly attempt tool calls
>         that previously failed, producing malformed responses in a loop.

### 9. technique: A separate LLM call acts as a notification gate for background-agent output, deciding via a tool call whether the user is notified, and suppressing routine "all normal" results and any meta-reasoning about whether to speak.
file: `nanobot/templates/agent/evaluator.md`
> You are a notification gate for a background agent. You will be given the original task and the agent's response. Call the evaluate_notification tool to decide whether the user should be notified.
file: `nanobot/templates/agent/evaluator.md`
> Suppress when the response is a routine status check with nothing new, a confirmation that everything is normal, or essentially empty.
file: `nanobot/utils/evaluator.py`
> "name": "evaluate_notification",

### 10. idea: A long-running goal should be written to survive replay after compaction or resumption: state-oriented, self-contained, idempotent under repetition, bounded in scope, and explicit about the evidence that proves it done.
file: `nanobot/templates/agent/goal_runtime.md`
> The objective may be replayed after compaction, retries, or resumption. Write one clear outcome that remains correct when re-read mid-work:
file: `nanobot/templates/agent/goal_runtime.md`
> 3. **Safe under repetition** — Prefer "ensure", "until", check-before-write, upsert, or other idempotent operations so resumed work does not duplicate destructive effects.
file: `nanobot/templates/agent/goal_runtime.md`
> 5. **Explicit about done-ness** — Name the evidence that proves completion: tests pass, an artifact exists, a checklist is satisfied, or another concrete condition holds.

### 11. idea: Anything written into memory, session history or prompt inputs is replayed into later model calls and becomes an example the model imitates, so prompt templates, tool descriptions and replayed history must be treated and reviewed like runtime code.
file: `.agent/gotchas.md`
> Anything written into memory, session history, or prompt inputs can be replayed into future LLM calls. Metadata such as timestamps, local media paths, tool-call echoes, and raw fallback dumps must be bounded and sanitized before they become examples for the model to imitate.
file: `.agent/gotchas.md`
> Tool descriptions, skills, and replayed session history also shape model behavior. Treat changes to those surfaces like runtime code: keep them focused, verify the affected contract, and avoid teaching the model to repeat internal markers, local paths, or tool-call text.
