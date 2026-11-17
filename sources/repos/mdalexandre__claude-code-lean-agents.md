---
repo: mdalexandre__claude-code-lean-agents
url: https://github.com/mdalexandre/claude-code-lean-agents
commit: 911e6c2458c7ddfe58189d38d2061b57238dbc90
studied: 2026-11-16
files_read: [README.md, agents/lean-worker.md, agents/lean-checker.md, hooks/lean_dispatch_nudge.py, scripts/measure_subagents.py, docs/ari/README.md, scripts/ari/evidence.py, scripts/ari/learn.py]
---
Two minimal Claude Code subagent definitions (a worker and a blind checker) that start with a small context, plus read-only scripts that measure subagent starting context and token burn from local transcripts.

## Items

### 1. finding: general-purpose subagents started at a median 131.1k tokens vs 7.4k (lean-worker) and 7.8k (lean-checker); 654 of 852 general-purpose runs (77%) never called an MCP tool
file: `README.md`
> | general-purpose | 852 | 131.1k | CLAUDE.md, skills list, MCP tool names and server instructions, agent list |
> | fork | 10 | 104.6k | the parent conversation |
> | Explore (built in) | 20 | 60.2k | skips CLAUDE.md |
> | Plan (built in) | 2 | 61.2k | skips CLAUDE.md |
> | **lean-worker** | 15 | **7.4k** | its own short rules and 8 tools |
> | **lean-checker** | 6 | **7.8k** | its own short rules and 6 tools |
file: `README.md`
> That is **17 to 18 times less** context per turn. And of those 852 general-purpose runs, 654 (77%) never called a single MCP tool, so they paid for a toolbox they never opened.
file: `README.md`
> - The numbers above come from one heavy setup (many skills, many MCP servers, long CLAUDE.md files) on Claude Code 2.1.296 on Linux. With a light setup the gap is smaller.
limits: one heavy setup (many skills, MCP servers, long CLAUDE.md) on Claude Code 2.1.296 on Linux; lean agents measured over only 15 and 6 runs; "With a light setup the gap is smaller."

### 2. finding: with deferred MCP tool definitions, connecting MCP servers added only about 15k tokens to a subagent's first request (121.5k vs 106.2k); CLAUDE.md files and the skills list are most of the rest
file: `README.md`
> MCP is not most of that load. Claude Code defers each MCP tool's full definition until the tool is used, so only the tool names and the server instructions come in at the start. Re-measured on Claude Code 2.1.301 with a headless all-tools subagent on the same setup, connecting the MCP servers added about 15k tokens to the first request (121.5k with them, 106.2k with none). The CLAUDE.md files and the skills list make up most of the rest.
limits: one setup, Claude Code 2.1.301, headless all-tools subagent; no trial count stated.

### 3. technique: shrink a subagent's starting context with a tool allowlist (no Skill, no mcp__ tools) plus omitClaudeMd, and replace the dropped CLAUDE.md with a few short house rules in the agent body
file: `agents/lean-worker.md`
> tools: Read, Write, Edit, Bash, Glob, Grep, WebFetch, WebSearch
> model: sonnet
> effort: medium
> maxTurns: 120
> omitClaudeMd: true
> autoCompactWindow: 300000
file: `README.md`
> - **`tools`** is an allowlist. Without the `Skill` tool and without any `mcp__` tools, the skills list and the MCP tool names and server instructions never enter the agent's context. This is where most of the saving comes from.
file: `agents/lean-worker.md`
> House rules (these replace the CLAUDE.md files this agent does not load):

### 4. idea: everything in a subagent's starting context is resent on every turn, so a heavy start load is multiplied by turn count; a lean agent in turn needs a self-contained brief
file: `README.md`
> Then it carries all of that on **every turn**, because each turn of an agent resends its whole context. A post on the Claude developer blog about task costs puts it plainly: "Every turn resends the conversation so far." Cached reads are cheap, but they still count toward your usage.
file: `README.md`
> - Smaller context is not free intelligence. A lean agent knows only what its brief says, so a vague brief gives a worse result than it would to an agent that read your CLAUDE.md.

### 5. technique: a PreToolUse hook on the Agent tool injects a reminder (or blocks with exit 2) when a general-purpose subagent is dispatched, unless the description names MCP or a skill; it fails open on parse errors
file: `hooks/lean_dispatch_nudge.py`
> NEEDS_FULL = re.compile(r"mcp__|\bmcps?\b|\bskills?\b", re.IGNORECASE)
file: `hooks/lean_dispatch_nudge.py`
>    if os.environ.get("LEAN_DISPATCH_BLOCK") == "1":
>         print(note, file=sys.stderr)
>         return 2
>     out = {"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext": note}}

### 6. technique: blind checker subagent never receives the producer's conclusion, cannot edit the artifact, and must report an untestable criterion as UNTESTED rather than PASS
file: `agents/lean-checker.md`
> You are an independent checker. You receive an artifact, acceptance criteria, and file paths. You never receive the producer's conclusion, and you do not assume the artifact is correct.
file: `agents/lean-checker.md`
> 2. For each criterion, run or read whatever decides it, and quote the deciding line or output. A criterion you could not test is UNTESTED, never PASS.
file: `README.md`
> **For blind QA, keep the brief blind.** Give lean-checker the artifact, the criteria and the file paths, never your own verdict. A checker told "I verified this works, please confirm" will usually confirm.

### 7. technique: token accounting dedupes streamed copies of one API request by requestId, keeping each usage field's maximum and classing copies IDENTICAL, STREAM_GROWTH, ZEROED_COPY or AMBIGUOUS; keeping the first copy would have dropped 4.4% of subagent output tokens
file: `scripts/ari/evidence.py`
> def duplicate_class(a: tuple[int, ...], b: tuple[int, ...]) -> str:
>     """Class of a second copy b against the request a (ARI2-R5). Fields are input, cache
>     5m, cache 1h, cache read, output."""
>     if a == b:
>         return "IDENTICAL"
>     if not any(a) or not any(b):
>         return "ZEROED_COPY"
>     if a[:4] == b[:4]:
>         return "STREAM_GROWTH"
>     return "AMBIGUOUS"
file: `docs/ari/README.md`
> * One API request is written as several assistant lines that share a `requestId`. It is counted once. Copies with different usage numbers are flagged as conflicts and each field keeps its largest value: later streamed copies carry the final output count of a partial earlier copy, and a resumed session can repeat a request with zeroed usage. On one 28 day real history, keeping the first copy instead would have dropped 4.4% of subagent output tokens.

### 8. technique: lessons mined from agent transcripts climb a gated lifecycle; QUALIFIED requires a supporting replay result, a checker other than the author, and at least one alternative explanation rejected by a test
file: `scripts/ari/learn.py`
> Lifecycle: DISCOVERED -> SPECIFIED -> CANDIDATE -> REPLAY_TESTED -> QUALIFIED ->
file: `scripts/ari/learn.py`
>         if not _who(last.get("checker")) or _who(last["checker"]) == _who(last.get("author")):
>             raise PromotionError("QUALIFIED needs a checker other than the author")
>         if not any(x.state == "REJECTED" for x in hs.explanations if x.id != last["explanation"]):
>             raise PromotionError("QUALIFIED needs at least one alternative rejected by a test")
