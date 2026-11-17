---
repo: daaain__claude-code-log
url: https://github.com/daaain/claude-code-log
commit: d802d9b0a4ef561f36acb484f481ee50734010f4
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, dev-docs/agents.md, dev-docs/dag.md, .claude/skills/foldyard/SKILL.md, claude_code_log/cli.py]
---
A Python CLI and TUI that converts coding-agent transcript JSONL (mainly Claude Code, experimentally Codex and Antigravity) into HTML, Markdown and JSON, reconstructing sub-agents, forks and compactions as a message DAG. Its agent relevance is in how it reduces past agent sessions for reuse as LLM context and what its docs record about the transcript format.

## Items

### 1. technique: Past agent transcripts are rendered at a chosen hierarchy depth (session > user > assistant > agent > tool > hook) into compact Markdown so they can be fed back to an LLM as context for review or distilling patterns.
file: `claude_code_log/cli.py`
> "How deep into the message hierarchy to render "
> "(session > user > assistant > agent > tool > hook); output stops "
> "at the named level. DEFAULT: tool. "
file: `README.md`
> The combination `--depth agent --format md --compact` produces condensed Markdown suitable as context for an LLM to review or distill patterns from past work:
file: `README.md`
> - `user` — just user prompts and steering (useful as input to a downstream agent, e.g. building a requirements doc)

### 2. instance: Claude Code compaction, as documented from observed transcripts: `/compact` writes a parentless `compact_boundary` entry plus a user-role summary that replaces the pre-compaction context (often 100k+ tokens). (unmeasured)
file: `dev-docs/dag.md`
> When the user runs `/compact`, Claude Code writes a `system/compact_boundary`
> entry with `parentUuid: null`, followed by a user entry carrying the summary
> (parsed as `CompactedSummaryMessage`). The pre-compaction context (often
> 100k+ tokens) is replaced by the summary — a real content discontinuity.

### 3. instance: Claude Code background sub-agents, as documented: the spawn returns a stub at once, and the agent's final answer arrives later as a synthetic user message wrapped in `<task-notification>`; sub-agent transcripts live in separate files. (unmeasured)
file: `dev-docs/agents.md`
> When the assistant emits `Task` with `run_in_background=True`, Claude
> Code returns immediately with an "Async agent launched successfully…"
> stub on the tool_result. The agent runs in a background subagent
> session; the assistant can poll explicitly via the `TaskOutput` tool;
> some time later, Claude Code injects a synthetic User entry whose
> `message.content` is a raw `<task-notification>…</task-notification>`
> block carrying the agent's final answer.
file: `dev-docs/dag.md`
> Subagent transcripts live in `<session>/subagents/agent-*.jsonl` with
> `parentUuid: null` on their first entry.

### 4. instance: An agent-facing skill describes a sandboxed dev box: the agent holds no push credential or real secrets, egress goes through an allow-listed host proxy, and a blocked host is to be escalated to the human rather than routed around. (unmeasured)
file: `.claude/skills/foldyard/SKILL.md`
> 1. **You cannot push.** No credential to the git remote reaches the box, by design. Read and
>    commit locally; the human pushes. Don't try to work around it — there is nothing to find.
> 2. **You hold no real secrets, and can't grant yourself any.** Posture state lives in the host's
>    home, outside the mount. `fy mode` *shows* posture anywhere; *setting* it is host-only.
> 3. **Your egress goes through the host's proxy** and may be allow-listed or walled. A blocked
>    host is a decision, not a bug — ask; don't route around it.

### 5. idea: Agent-facing docs should point the agent to the tool's own introspection commands rather than restating behaviour, because live tool output cannot drift from the installed version while a written summary can.
file: `.claude/skills/foldyard/SKILL.md`
> Foldyard is introspectable, and its own output is always current — prefer it over any summary
> (including this one):

### 6. instance: CLAUDE.md declares code authoritative over the agent-facing architecture docs ("if they disagree, the doc is wrong") and requires updating the deep-dive in the same commit; features move from spec in work/ to as-built dev-docs/. (unmeasured)
file: `CLAUDE.md`
> `dev-docs/` is **as-built reference** — the code is the authoritative
> source. When a non-trivial change alters behavior, structure, or
> invariants documented in a deep-dive, update the relevant page in
> the same commit (or as a prompt follow-up). If `dev-docs/` and the
> code disagree, the doc is wrong.
