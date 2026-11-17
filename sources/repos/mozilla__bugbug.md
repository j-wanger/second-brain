---
repo: mozilla__bugbug
url: https://github.com/mozilla/bugbug
commit: e7e388abb01a44b189e93a48fde14f8a7926dfdf
studied: 2026-11-16
files_read: [README.md, docs/hackbot/README.md, docs/hackbot/security.md, docs/hackbot/actions.md, docs/hackbot/tools.md, docs/hackbot/runtime.md, docs/hackbot/agents.md, docs/code-review-skills.md, agents/build-repair/README.md, agents/build-repair/evals/verify.py, agents/build-repair/hackbot_agents/build_repair/config.py, agents/build-repair/hackbot_agents/build_repair/agent.py, agents/build-repair/hackbot_agents/build_repair/prompts.py, agents/frontend-triage/README.md, services/hackbot-api/app/actions_applier.py, libs/hackbot-runtime/hackbot_runtime/actions/agents.py, libs/hackbot-runtime/hackbot_runtime/actions/recorder.py, bugbug/tools/code_review/review_context.py, bugbug/tools/code_review/scorer.py, bugbug/tools/suggestion_filtering/prompts.py]
---
Mozilla's bugbug: classic ML models for Bugzilla plus "Hackbot", a platform that runs Claude-based agents (bug fix, build repair, test repair, triage, code review) in containers against Firefox, Bugzilla and Phabricator, with write effects recorded during the run and applied afterwards.

## Items

### 1. technique: Agents never mutate external systems mid-run; write tools only record intents, applied after the run succeeds, idempotently, with per-agent opt-in auto-apply and a defense-in-depth status check.
file: `docs/hackbot/actions.md`
> An agent never mutates Bugzilla, Phabricator, TestRail or Slack, and never sends mail, while
> it runs. It calls a tool that **records what it intends to do**; hackbot-api performs it
> after the run has finished and is known good.
file: `docs/hackbot/actions.md`
> Rows are committed one action at a time, and an `applied` row is never reapplied — so a
> retried event or a repeated manual apply-all is safe and resumes where it stopped.
file: `services/hackbot-api/app/actions_applier.py`
>     if run.status != RunStatus.succeeded.value:
>         log.info("Skipping actions for run %s (status=%s)", run.run_id, run.status)
>         return

### 2. idea: Split write tools into several narrow tools rather than one tool with mode flags, so a wrong optional argument cannot turn an update into a create.
file: `docs/hackbot/actions.md`
> `submit_patch` and `update_patch` are deliberately separate, each taking only the
> parameters its own case needs, so a model cannot create a revision when it meant to update
> one by getting an optional argument wrong. That is the general pattern for write-actions:
> prefer several narrow tools over one with mode flags.

### 3. technique: Write-action tools are added only to the fix stage of a two-stage agent; the read-only analysis stage cannot submit anything before a verified fix exists.
file: `agents/build-repair/hackbot_agents/build_repair/agent.py`
>             # Reporting is confined to the fix stage: the analysis stage must not
>             # submit anything before there is a verified fix.
file: `agents/build-repair/hackbot_agents/build_repair/agent.py`
>                 fix_allowed_tools = [
>                     *allowed_tools,
>                     *actions_to_tool_names(ENABLED_ACTION_TYPES),
>                 ]

### 4. instance: Two-stage agents (read-only verdict, then fix only if warranted, often on different models) keep "nothing to fix" outcomes cheap. (unmeasured)
file: `docs/hackbot/agents.md`
> Several agents run in **two stages** — a read-only analysis stage that reaches a verdict,
> then a fix stage that only runs if the verdict warrants it. The two stages often use
> different models. This keeps a "nothing to fix here" outcome cheap. When the verdict is

### 5. technique: Agent-to-agent chaining is a recorded action restricted to a code-declared allowlist; any other agent name is refused as a tool error that lists the allowed names.
file: `libs/hackbot-runtime/hackbot_runtime/actions/agents.py`
>     allowed = _allowed.get(recorder, frozenset())
>     if agent not in allowed:
>         raise ToolError(
>             f"{agent!r} cannot be started from this run; allowed: "
>             + (", ".join(sorted(allowed)) or "none")
>         )

### 6. instance: The agent container is treated as least trusted: API keys live in a loopback broker sidecar exposing read-only MCP servers, model access uses short-lived federated tokens. (unmeasured)
file: `docs/hackbot/security.md`
> The central constraint: **an agent container is the least trusted component in the system.**
> It runs model-directed code against untrusted input (bug reports, review comments, CI logs),
> so it is given no durable credential and no ability to change anything directly.
file: `docs/hackbot/security.md`
> It exposes only what a run legitimately needs, and only reads — every write goes through the
> recorded-actions path instead.

### 7. idea: A tool's docstring and parameter descriptions are the prompt for that tool; derive the model-visible schema from the function so they cannot drift.
file: `docs/hackbot/tools.md`
> So the docstring and the `Annotated[..., Field(description=...)]` hints **are** the prompt
> for that tool. They are worth writing carefully — they are what the model reads to decide
> whether and how to call it.

### 8. technique: Cross-action references `{{actions.<id>.<field>}}` resolve at apply time; an unresolvable placeholder is left as-is and logged so the action fails visibly instead of posting mangled text.
file: `docs/hackbot/actions.md`
> An unresolvable placeholder is **left as-is and logged**, rather than raising. The action
> then fails with an error a human can read, instead of silently posting mangled text.
file: `services/hackbot-api/app/actions_applier.py`
> def resolve_placeholders(value: Any, results_by_ref: dict[str, dict]) -> Any:

### 9. technique: Code-review context is injected by path-matching rules from a repo's review-context.toml, preceded by a manifest recording each item's source, matched rules, trust reason, byte count and SHA-256.
file: `docs/code-review-skills.md`
> Loaded content is preceded by an `<external_content_manifest>` block. The
> manifest excludes the body text and records each item's name, source, source
> type, matched rules, trust reason, byte count, and SHA-256 digest.
file: `bugbug/tools/code_review/review_context.py`
>             bytes=len(encoded),
>             sha256=hashlib.sha256(encoded).hexdigest(),

### 10. technique: The build-repair eval skips examples whose landed fix predates the latest training cutoff among the models used, to avoid contamination.
file: `agents/build-repair/evals/verify.py`
>     cutoffs = [c for m in models if (c := MODEL_CUTOFF_DATES.get(m)) is not None]
>     if not cutoffs:
>         return False
>     return date.fromisoformat(fix_commit_date[:10]) < max(cutoffs)
file: `agents/build-repair/README.md`
> The harness skips examples whose fix
> landed before the production model's training cutoff (`MODEL_CUTOFF_DATES` in
> `evals/verify.py`) to avoid contamination.

### 11. technique: Generated review comments pass an LLM filter (keep bugs/readability, drop praise, restatement, "ensure it exists") with rejected-example few-shots; the scorer reports precision/recall split by retained vs excluded.
file: `bugbug/tools/suggestion_filtering/prompts.py`
> Exclude comments that:
> - only describe the change;
> - restate obvious facts like renamed variables or replaced code;
> - include praising;
> - ask if changes are intentional or ask to ensure things exist.
file: `bugbug/tools/code_review/scorer.py`
>         retained_indices = set(
>             self.filtering_tool.get_indices_of_retained_comments(generated_comments)
>         )

### 12. instance: Unattended-run prompt tells the agent nobody can answer, and gives tree-specific rules to keep huge outputs out of context (no whole CI logs, windowed reads clipped in width). (unmeasured)
file: `agents/build-repair/hackbot_agents/build_repair/prompts.py`
> - Never read or cat a whole CI log; they run to six figures of lines. Read a window
>   with `sed -n`, and clip the width as well as the line count with `| cut -c1-200`,
>   because a single log line can be 10 KB.
