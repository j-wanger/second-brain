---
repo: langchain-ai__open-swe
url: https://github.com/langchain-ai/open-swe
commit: 82fc84aa522eabf41fa126be52d61fceebf2e295
studied: 2026-11-16
files_read: [README.md, AGENTS.md, openwiki/workflows/context-engineering.md, openwiki/architecture/middleware-stack.md, openwiki/architecture/reviewer-and-analyzer.md, evals/reviewer/README.md, evals/reviewer/judge.py, mda/instructions.md, mda/rt/middleware.py, mda/rt/subdir_agents.py, mda/rt/tool_errors.py, mda/rt/offload.py, mda/rt/loop.py, mda/rt/model_retries.py, openswe/input_messages.py, openswe/tools/add_finding.py, openswe/reviewer.py]
---
An asynchronous coding agent and PR reviewer triggered from Slack, Linear and GitHub, built on deepagents/LangGraph and now run on "Managed Deep Agents" with ordered middleware around every model and tool call. Note: the `openwiki/` docs (generated 2026-09) cite `agent/...` paths that no longer exist; the middleware now lives in `mda/rt/`, so items below rely on current code where possible.

## Items

### 1. technique: After each successful read_file, load ancestor AGENTS.md files (shallowest to deepest, capped at 1_000 lines and 64 * 1024 bytes each) and append them to the tool result as a system-reminder where deeper scope wins.
file: `mda/rt/subdir_agents.py`
> _MAX_AGENTS_LINES = 1_000
> _MAX_AGENTS_BYTES = 64 * 1024
file: `mda/rt/subdir_agents.py`
>         "<system-reminder>\n"
>         f"Loaded applicable AGENTS.md instructions for `{file_path}`. "
>         "Follow these before editing files under their scopes; more deeply nested "
>         "instructions take precedence.\n\n"

### 2. technique: Identity/context blocks are deduplicated by SHA-256 hash, but only blocks after the summarization cutoff count as seen, so context summarized away is reintroduced.
file: `openswe/input_messages.py`
> def visible_dynamic_context_hashes(state: Mapping[str, Any]) -> set[str]:
>     """Context hashes the model can still see, so the rest is reintroduced.
>
>     Summarization replaces everything before ``cutoff_index`` with a summary, so a
>     context block behind the cutoff is gone from the prompt while still sitting in
>     state. Treating it as introduced is what leaves the model unable to resolve a
>     sender it is still being shown messages from.
>     """
file: `openswe/input_messages.py`
>         context_hash = hashlib.sha256(canonical.encode()).hexdigest()

### 3. technique: Tool exceptions become structured error ToolMessages the model can act on, but an unreachable sandbox ends the run after notifying the person, since every later call would fail too.
file: `mda/rt/tool_errors.py`
> A sandbox that stopped answering, or never booted, is the exception: nothing the model
> does next can succeed, so the backend tells the person, with why where known, and the
> run ends.
file: `mda/rt/tool_errors.py`
>             if not _sandbox_unreachable(exc):
>                 logger.exception("Tool call failed", extra={"tool_name": request.tool_call["name"]})
>                 return _error(request, {"error": str(exc), "error_type": type(exc).__name__})
>             # Every later call would meet the same dead sandbox, so the run ends here once
>             # the person knows.

### 4. technique: When the sandbox rejected a command before it started, the tool error tells the model explicitly that nothing ran and nothing changed, making a retry safe.
file: `mda/rt/tool_errors.py`
>                     "recovery": "sandbox_transient",
>                     "error": (
>                         "The sandbox connection was rejected before this command started, so "
>                         "nothing ran and nothing changed."
>                     ),

### 5. technique: The reviewer's add_finding tool validates the anchor against the PR's changed-line set and rejects out-of-diff findings with an explicit "do not re-anchor or retry", instead of failing later at publish.
file: `openswe/tools/add_finding.py`
>     if not in_diff:
>         return {
>             "success": False,
>             "in_diff": False,
>             "error": (
>                 "Out-of-diff findings are disabled. This finding's lines are not "
>                 "part of this PR's diff. Only file findings anchored to a line the "
>                 "PR changed. Do not re-anchor or retry."
>             ),
>         }

### 6. technique: Attacker-controlled PR text is wrapped in XML data blocks, and any closing wrapper tag inside it is rewritten to an inert form so the content cannot break out of the block.
file: `openswe/reviewer.py`
> def _escape_for_data_block(text: str) -> str:
>     """Neutralize closing tags so an attacker-controlled body can't break out.
file: `openwiki/architecture/reviewer-and-analyzer.md`
> PR title/body, existing review-thread comments, and finding replies are attacker-controlled GitHub content. The renderer places them in XML data blocks, treats their contents as data rather than instructions, validates login attributes against the GitHub login grammar, and neutralizes wrapper closing tags with `_escape_for_data_block`.

### 7. technique: For observability, selected tools get a required `display_description` argument inserted first in the schema so the model writes a human label before the arguments; the tool runs without it.
file: `mda/rt/middleware.py`
>     Each named tool the model is offered takes a required ``display_description``,
>     first so the model writes it before the rest. The tool call keeps it, so the
>     transcript records it, and the tool runs without it.

### 8. technique: The reviewer eval keeps the external benchmark's judge prompt and judge model verbatim so scores stay comparable, and judges the full candidates-by-goldens matrix so matching is order-independent.
file: `evals/reviewer/judge.py`
> The judge prompt is kept verbatim from
> withmartian/code-review-benchmark `step3_judge_comments.py` so scores are
> directly comparable to martian's published numbers.
file: `evals/reviewer/README.md`
> - `judge_match` evaluates the full deduplicated `n_candidates × n_goldens` matrix so matching is order-independent and its reasoning remains auditable in LangSmith.
file: `evals/reviewer/README.md`
> The `openswe-reviewer-v1` dataset holds the earlier 136 uncategorized goldens; scores across the two datasets are not comparable.

### 9. instance: Sender metadata is sent as separate messages rather than spliced into a past user message, because editing cached history changes the transcript and breaks prompt caching (unmeasured).
file: `openwiki/workflows/context-engineering.md`
> It deliberately does not splice sender metadata into a historical user message, because changing cached history would make later invocations send a different transcript.
