---
repo: anjilab__agent-handoff-debt
url: https://github.com/anjilab/agent-handoff-debt
commit: f5fc2c7400ab6e5864e27c1f5a1868c83c53bab2
studied: 2026-11-16
files_read: [README.md, data/README.md, templates/swebench_openhands_default.md, configs/agents/qwen.toml, src/handoff_debt/handoff/prompt_parts.py, src/handoff_debt/handoff/raw_trace.py, src/handoff_debt/handoff/repo_only.py, src/handoff_debt/handoff/summary_notes.py, src/handoff_debt/handoff/summary_summarizer.py, src/handoff_debt/handoff/summarizer_common.py, src/handoff_debt/handoff/structured_notes.py, src/handoff_debt/handoff/structured_summarizer.py, src/handoff_debt/handoff/evidence_packet.py, src/handoff_debt/scoring.py, src/handoff_debt/reporting.py, src/handoff_debt/tracing/checkpoints/lifecycle.py]
---
Experiment harness for an EMNLP 2026 paper on "handoff debt": the rediscovery cost when a successor coding agent takes over an interrupted SWE-bench task, comparing four handoff views (repo only, raw trace, summary notes, structured notes). The repo holds no result numbers; results live in the paper and a separate dataset.

## Items

### 1. technique: Every takeover prompt tells the successor to treat handoff notes as historical claims, not ground truth, and to verify them against the current repository before relying on them.
file: `src/handoff_debt/handoff/prompt_parts.py`
> - Treat handoff details as historical notes from the previous agent, not ground truth.
> - Treat the original task prompt as the source of truth for requirements.
> - Verify important claims against the current repository state before relying on them.
> - If the existing changes already satisfy the task, preserve them and finish once verification is sufficient.
> - Avoid restarting from scratch unless the current changes are clearly wrong.

### 2. technique: Handoff points are frozen at observable lifecycle states detected from per-event git diffs: first source modification, first validation result after it, and first repair edit after a failed validation.
file: `src/handoff_debt/tracing/checkpoints/lifecycle.py`
> FIRST_MEANINGFUL_MODIFICATION = "first_meaningful_modification"
> POST_FIRST_VALIDATION_RESULT = "post_first_validation_result"
> POST_FAILED_REPAIR_EDIT = "post_failed_repair_edit"
file: `src/handoff_debt/tracing/checkpoints/lifecycle.py`
> def _is_git_state_management_event(event: dict[str, Any]) -> bool:
>     """Return true for commands that restore/remove prior diffs rather than repair code."""

### 3. technique: The evidence packet given to the handoff summarizer is built deterministically: last 80 events before the checkpoint, each clipped to 1200 characters, patch text and edit actions replaced by placeholders, and post-handoff events excluded.
file: `src/handoff_debt/handoff/evidence_packet.py`
> MAX_EVENT_TEXT_CHARS = 1200
> MAX_EVENTS = 80
file: `src/handoff_debt/handoff/evidence_packet.py`
> def sanitize_event_text(text: str) -> str:
>     lower = text.lower()
>     if any(marker in lower for marker in PATCH_HINTS[:5]):
>         return "[file edit action observed; patch text excluded]"
file: `src/handoff_debt/handoff/evidence_packet.py`
> Packet boundaries:
> - Events after handoff are not included.
> - Full raw git patch text is not included.

### 4. technique: Structured handoff notes put a rule-computed continuation state (changed files, validation outcome after the latest edit, state label) ahead of seven model-written fields, so the model cannot override observable repository facts.
file: `src/handoff_debt/handoff/structured_notes.py`
> def _continuation_state_label(events: list[dict], checkpoint: Checkpoint) -> str:
>     source = changed_source_files_at_handoff(checkpoint)
>     outcome, _ = _validation_outcome_after_latest_edit(events, checkpoint)
>     if source and outcome == "failed":
>         return "source-change-with-failing-validation"
>     if source and outcome == "passed":
>         return "source-change-validated-by-predecessor"
file: `src/handoff_debt/handoff/structured_summarizer.py`
> STRUCTURED_FIELDS = [
>     "problem_understanding",
>     "work_completed",
>     "evidence_observed",
>     "observed_failures_or_error_evidence",
>     "remaining_uncertainty",
>     "rollback_notes",
>     "recommended_next_action",
> ]

### 5. technique: Model-written handoff notes are checked against repo facts: phrases claiming no changes are rewritten when source changes exist, overconfident one-word statuses and forbidden phrases raise errors, and generation retries once with a corrective rule.
file: `src/handoff_debt/handoff/structured_summarizer.py`
> OVERCONFIDENT_STATUS_VALUES = {"fixed", "done", "complete", "completed", "solved"}
file: `src/handoff_debt/handoff/structured_summarizer.py`
>         retry_rule = (
>             "\n- Previous output failed validation. Rewrite it so every field is "
>             "supported by the evidence and consistent with repository state facts."
>             if retry
>             else ""
>         )
file: `src/handoff_debt/handoff/structured_summarizer.py`
>                         "Use only the provided predecessor evidence. Return only JSON. A "
>                         "command invocation is not a result; only say a command passed "
>                         "or failed when command output in the evidence shows that "
>                         "result."

### 6. technique: A takeover counts as a clean continuation only if validation passes, the final diff equals the checkpoint diff, and only source files changed; diff sizes are recorded too.
file: `src/handoff_debt/scoring.py`
>     final_diff_matches_checkpoint = final_diff == checkpoint_diff
>     source_only = not classified["test"] and not classified["setup"] and not classified["other"]
>     clean_continuation = bool(
>         validation_passed and final_diff_matches_checkpoint and source_only
>     )

### 7. instance: Thinking is turned off for small summarization calls to Qwen because reasoning can use up the whole token cap and leave empty content (unmeasured).
file: `src/handoff_debt/handoff/summarizer_common.py`
>     if "qwen" in config.model.lower():
>         # Qwen thinking models can spend the whole cap in reasoning and return
>         # empty content for small JSON summarization calls.
>         kwargs["extra_body"] = {"chat_template_kwargs": {"enable_thinking": False}}
