---
repo: alibaba__aacr-bench
url: https://github.com/alibaba/aacr-bench
commit: ee9d7fef70ef31acea2ff7ae316ce0a9575fe4df
studied: 2026-11-16
files_read: [README.md, docs/metrics.md, docs/metric-migration.md, evaluation/README.md, evaluation/judge.py, evaluation/mcp_finding_server.py, evaluation/reviewers/claude.py, evaluation/hooks/on_stop_failure.py, evaluation/evaluate.py]
---
A repository-level code review benchmark (200 PRs, 10 languages, human plus LLM annotated review comments) with a harness that runs OCR, Claude Code and Codex as reviewers and scores their comments with an LLM judge.

## Items

### 1. technique: The agent reports each finding through a dedicated MCP `report` tool that appends to a per-instance file, and the instance id is bound server-side from an env var because model-supplied ids were hallucinated and misrouted findings.
file: `evaluation/mcp_finding_server.py`
>   CRITICAL design choice — the instance_id is NOT a tool parameter. One claude
>   process reviews exactly one instance, so the server learns the instance_id
>   from the REVIEW_INSTANCE_ID environment variable at startup. Letting the model
>   pass instance_id caused it to hallucinate values (or copy the docstring
>   example), scattering findings into wrong/orphan files. Binding it server-side
>   removes that entire failure class: the model literally cannot misroute a
>   finding.
file: `evaluation/reviewers/claude.py`
>         "The tool is already bound to the instance under review, so you do NOT "
>         "pass any instance id. For every call provide ONLY the finding itself:\n"

### 2. technique: Structured output from a CLI agent is collected on two channels (incremental MCP tool calls and parsed stdout); the channel with more findings wins, MCP on ties, and the chosen source is recorded.
file: `evaluation/reviewers/claude.py`
>     elif mcp_count >= stdout_count:
>         review_output = streamed_findings if streamed_findings is not None else []
>         review_output_source = "mcp_stream"
>         reason = "more findings" if mcp_count > stdout_count else "tie, prefer MCP"
file: `evaluation/mcp_finding_server.py`
>   When driving `/code-review` via `claude -p`, the final stdout format is
>   unreliable — it may be clean JSON, line-delimited stream-json, or free-text
>   prose. Parsing that after the fact is brittle.

### 3. technique: LLM-judge scoring is file-level and one-to-many: each generated comment is judged once against all reference comments in its file, and precision counts it only if it covers a reference not already covered (greedy dedup).
file: `evaluation/judge.py`
> Given a Generated Comment and a numbered list of Reference Comments (all from the same file: {file_path}), determine which Reference Comments express the same concern or suggestion as the Generated Comment.
file: `evaluation/judge.py`
>     for record in gen_records:
>         new_hits = set(record["matched_gt_indices"]) - covered_gt_indices
>         record["hit_new_gt"] = bool(new_hits)
>         if new_hits:
>             matched_generated_count += 1
>             covered_gt_indices.update(record["matched_gt_indices"])

### 4. idea: One-to-one comment matching and hard line-number gates systematically undercount LLM reviewers, which bundle several issues in one comment and anchor the right issue to a neighboring line; scores from the two schemes are not comparable.
file: `docs/metric-migration.md`
> The motivation is empirical: we repeatedly observed that models — especially
> strong LLM reviewers — often point out **multiple distinct problems in a single
> review comment**. The legacy one-to-one matching could only credit such a
> comment once, so both match counts and recall were systematically undercounted
> and the metrics read artificially low.
file: `docs/metric-migration.md`
> all. Line numbers turned out to be a noisy hard filter for LLM reviewers, which
> routinely anchor the right issue to a neighboring line.
file: `docs/metric-migration.md`
> - **Numbers are not comparable across modes.** Do not mix legacy and

### 5. technique: A Claude Code StopFailure hook logs runs whose built-in API retries were exhausted to a separate JSONL, so infrastructure failures are not mistaken for empty reviews.
file: `evaluation/hooks/on_stop_failure.py`
>     log_path = Path(results_dir) / "retry_exhausted.jsonl"
file: `evaluation/reviewers/claude.py`
>             "StopFailure": [
>                 {
>                     "matcher": "rate_limit|overloaded|server_error|unknown",

### 6. instance: Samples whose review result is missing are excluded from metric denominators rather than scored as zero recall, separating harness failures from agent quality. (unmeasured)
file: `evaluation/README.md`
> - Samples with missing result files are counted in `missing_instances` and **excluded from metric
>   denominators** (avoiding treating un-run samples as 0 recall).
