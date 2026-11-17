---
repo: anthropics__claude-agent-sdk-python
url: https://github.com/anthropics/claude-agent-sdk-python
commit: 8abce1165075a20f5fe0e257b2306b4037bae37e
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, CHANGELOG.md, examples/session_stores/README.md, .claude/skills/verify/SKILL.md, .claude/agents/test-agent.md, .github/egress-firewall.yaml, .github/scripts/check_workflow_hardening.py, src/claude_agent_sdk/types.py, src/claude_agent_sdk/__init__.py, src/claude_agent_sdk/_internal/transcript_mirror_batcher.py, src/claude_agent_sdk/_internal/session_resume.py, src/claude_agent_sdk/_internal/session_summary.py, src/claude_agent_sdk/testing/session_store_conformance.py]
---
The Python SDK that drives the Claude Code CLI as a subprocess to build agents: one-shot and interactive sessions, in-process MCP tools, hooks, permissions, subagents, and pluggable external storage for session transcripts.

## Items

### 1. technique: Session transcripts are mirrored to an external store off the streaming hot path: batched per turn or when over 500 entries / 1 MiB, 3 attempts with 0.2 s and 0.8 s backoff, timeouts not retried, failures reported but never raised.
file: `src/claude_agent_sdk/_internal/transcript_mirror_batcher.py`
> MAX_PENDING_ENTRIES = 500
> MAX_PENDING_BYTES = 1 << 20  # 1 MiB
> SEND_TIMEOUT_SECONDS = 60.0
>
> # Bounded retry for transient adapter failures. Backoff list length must be
> # MAX_ATTEMPTS - 1 (one delay between each pair of attempts).
> MIRROR_APPEND_MAX_ATTEMPTS = 3
> MIRROR_APPEND_BACKOFF_S = (0.2, 0.8)
file: `src/claude_agent_sdk/_internal/transcript_mirror_batcher.py`
>     Adapter failures are retried (``MIRROR_APPEND_MAX_ATTEMPTS`` attempts
>     total) with short backoff; timeouts are not retried since the in-flight
>     call may still land. Only after the final attempt fails is the batch
>     dropped and reported via ``on_error``. Failures never raise — the
>     local-disk transcript is already durable so the session must continue
>     unaffected. Adapters should dedupe by ``entry["uuid"]`` when present
>     (some entry types lack a uuid) since a retried batch may partially
>     overlap a prior partial write.

### 2. technique: Resuming a session held in an external store: load the transcript, write it into a temporary directory laid out like the agent's local config dir, and point the agent subprocess at it via an environment variable.
file: `src/claude_agent_sdk/_internal/session_resume.py`
> ``options.session_store``, the session JSONL almost certainly does not exist on
> local disk — it lives in the external store. The CLI subprocess only knows how
> to resume from a local file. This module bridges the gap: it loads the session
> from the store, writes it to a temporary directory laid out exactly like
> ``~/.claude/``, and returns the path so the caller can point the subprocess at
> it via ``CLAUDE_CONFIG_DIR``.

### 3. technique: Rewinding a conversation by truncating resume is guarded: the caller names the turn it means to drop, and the load is refused if the dropped range holds anything else (a queued user message or task notification the caller never saw).
file: `src/claude_agent_sdk/types.py`
>     When set, the CLI validates at load time that every transcript entry after
>     the ``resume_session_at`` point is attributable to that turn, and refuses
>     the resume otherwise — e.g. when the discarded range contains a queued
>     user message or task notification the session absorbed mid-turn that the
>     caller had not yet observed.
file: `src/claude_agent_sdk/types.py`
>     as deterministic: clear the pending fork target and resume plainly rather
>     than retrying the same request.

### 4. technique: Pluggable session-memory backends are checked by a shipped behavioral conformance suite; the docs say it proves correctness, not resilience. The suite's docstring says 14 contracts, the examples README says 13.
file: `src/claude_agent_sdk/testing/session_store_conformance.py`
> Call :func:`run_session_store_conformance` from an async test to assert the
> 14 behavioral contracts every adapter must satisfy.
file: `examples/session_stores/README.md`
> in-memory default. Each adapter here passes the full 13-contract conformance
> suite.
file: `examples/session_stores/README.md`
> - `run_session_store_conformance` proves *correctness*, not *resilience* —
>   load-test your adapter under your expected throughput.

### 5. technique: A per-session summary sidecar is folded incrementally on each append (set-once or last-wins fields), so listing sessions needs one call instead of loading every transcript.
file: `src/claude_agent_sdk/_internal/session_summary.py`
> :func:`fold_session_summary` lets a store maintain a per-session
> :class:`SessionSummaryEntry` sidecar incrementally inside ``append()`` so
> ``list_sessions_from_store()`` can fetch all metadata in a single
> ``list_session_summaries()`` call instead of N per-session ``load()`` calls.
>
> Every derived field is append-incremental (set-once or last-wins) so adapters
> never need to re-read previously appended entries.

### 6. technique: CI jobs that run an agent are confined: egress-firewall runner with an enforced host allow list, `--permission-mode auto`, no publishing credentials; a script fails the build when a Claude-calling job breaks these rules.
file: `CLAUDE.md`
> Workflow jobs in this repository that call Claude run with three protections.
> Keep them when you add or edit a workflow.
file: `CLAUDE.md`
> PyPI upload rights come from trusted publishing, which PyPI grants only to jobs
> in the `production` environment, so keep jobs that call Claude out of that
> environment.
file: `.github/egress-firewall.yaml`
> mode: enforce
file: `.github/scripts/check_workflow_hardening.py`
>         return "add '--permission-mode auto' to 'claude_args' under the step's 'with:'"

### 7. instance: The system prompt is built on a session's first request and reused for every later request, including after resume, so prompt edits take effect only after compaction or in a new session unless snapshotting is turned off (unmeasured).
file: `README.md`
> By default, Claude Code builds the system prompt on a session's first request, records it, and reuses it on every later request, including after you resume the session. A changed custom prompt, or changed `append` text on the `claude_code` preset, then has no effect until the session is compacted or you start a new session.

### 8. instance: Large tool results are kept inline only up to a per-tool character size, beyond which they are persisted to a file and shown as a preview; the SDK forwards that size per tool (unmeasured).
file: `src/claude_agent_sdk/__init__.py`
>     ``maxResultSizeChars`` (``max_result_size_chars``) is not an MCP hint but
>     a Claude Code one: the size, in characters, up to which Claude Code keeps
>     this tool's result inline instead of persisting it to a file and showing
>     a preview. It travels to the CLI in the tool's ``_meta``.

### 9. instance: An agent-facing verify skill tells the agent to exercise side-effecting release scripts only against stub binaries on a temp PATH with an isolated HOME, never the real installer (unmeasured).
file: `.claude/skills/verify/SKILL.md`
> Instead, put stub `curl` / `bash` / `powershell` on a temp `PATH` and drive the
> script under `env -i` with an isolated `HOME` (so `find_installed_cli()` cannot
> discover the real binary and copy it into `src/claude_agent_sdk/_bundled/`).
