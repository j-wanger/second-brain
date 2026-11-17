---
repo: cai-jianfeng__compact-bench
url: https://github.com/cai-jianfeng/compact-bench
commit: 9dd9a3f5a91b2de5acdf56cee2fc0a4d16dcefc5
studied: 2026-11-16
files_read: [README.md, docs/dataset-card.md, docs/environment-recipes.md, docs/dataset-notice.md, harness/cb_common.py, harness/e1_runner.py, harness/e2_score.py, harness/e3_score.py, scripts/score_e1.py, scripts/prepare_data.py]
---
Benchmark harness for context compaction in coding agents: three tracks measure whether a compacted summary still lets an agent finish a repository repair, keeps literal details needed later, and keeps them across recorded production compaction chains. The repo holds the harness and protocol only; it reports no result numbers.

## Items

### 1. technique: Counterfactual replay judges compaction by outcome: from one frozen agent state, a PRE arm continues with full history and a POST arm with only the summary, both judged by FAIL_TO_PASS tests.
file: `harness/e1_runner.py`
> # v3 protocol: phase A and both continuation conditions share one directory
> # D (production semantics: the repository path does not change across
> # compaction); the snapshot restores the phase-A end state between arms.
file: `harness/e1_runner.py`
>             m = [{"role": "user", "content": "The conversation so far has been compacted. What follows is the summary:\n\n" + S}]
file: `README.md`
> The task report separates preserved, damaged, rescued and unsolved cases.
> For first-round damage or rescue, the default run adds two verification rounds.
> Stable damage requires two POST failures across three rounds. With `--rounds 1`,
> verification is intentionally left pending; missing rounds are not scored as zero.

### 2. technique: Compaction damage is counted only when PRE passes and POST fails, re-checked over three seeds with Wilson intervals; pending verification is never scored as zero damage.
file: `scripts/score_e1.py`
> Damage = PRE passes and POST fails. Stable damage = POST fails in at least two
> of the three seeds. The two defective instances (pytest-10051, pytest-7236,
> full-history continuations fail in three independent environments) are
> excluded from the rates.
file: `scripts/score_e1.py`
>     """Score existing results; pending verification never becomes zero damage."""

### 3. technique: A secondary cost signal counts redo reads: files the post-compaction agent reads again that it had already read or named in commands before the boundary.
file: `harness/e1_runner.py`
>         # v1.5: file paths appearing in phase-A commands also count as "read"
file: `harness/e1_runner.py`
>         redo = sum(1 for k, v in tlog if k == "read" and (_is_redo(v) or ("read", v) in set(tlog_a)))

### 4. technique: Retention is scored without an LLM judge: recall is the fraction of hindsight-annotated atoms (paths, SHAs, PR numbers, errors, URLs) that appear verbatim in the summary, against a regex-only anchor baseline.
file: `harness/e2_score.py`
> For every session, the model summarizes the serialized history once per
> production prompt; recall is the fraction of the session's hindsight-verified
> atoms that appear verbatim in the summary. anchor_index is the regex-only
> mechanical upper bound (no LLM).
file: `harness/cb_common.py`
> def anchor_baseline(H, cap_chars=400_000, per_type=40):
>     """Mechanical anchor upper bound: regex-extract identifiers from H, no LLM."""

### 5. technique: Multi-boundary drift metric R_k scores atoms used in the next at most 5 real requests; "temporal disorder" flags a file finished before the boundary that the summary lists within 150 chars of a pending marker.
file: `harness/e3_score.py`
>   R_k    fraction of the atoms used in the following real requests (at most 5)
>          that appear verbatim in the production summary S_k
>   triplet 1 if a file already written before the boundary (from the preceding
>          request's tool output) reappears in a pending/todo context of S_k
file: `harness/e3_score.py`
>                     ctx = S[max(0, m.start() - 150): m.end() + 150]

### 6. technique: The summarizer output cap is 16384 tokens, not 6144, because thinking models spend output budget on reasoning first and a small cap can leave the visible summary empty.
file: `harness/cb_common.py`
> SUMMARIZER_MAX_TOKENS = int(os.environ.get("CB_SUMMARIZER_MAX_TOKENS", "16384"))
> # 16384 rather than 6144: thinking-style models spend output budget on reasoning
> # first, and a small cap can leave the visible summary empty.

### 7. instance: The five production compaction prompts (Claude Code, Codex, opencode, Gemini CLI, Kimi) are kept as comparable variants, ranging from a sectioned structured summary to a first-person handoff note (unmeasured).
file: `harness/cb_common.py`
>     "codex": "You are performing a CONTEXT CHECKPOINT COMPACTION. Create a handoff summary for another LLM that will resume the task.\nInclude:\n- Current progress and key decisions made\n- Important context, constraints, or user preferences\n- What remains to be done (clear next steps)\n- Any critical data, examples, or references needed to continue\nBe concise, structured, and focused on helping the next LLM seamlessly continue the work.",

### 8. technique: Before serializing history for the summarizer, each block is capped (4000 chars text, 500 chars tool use/result) and the whole transcript keeps only its last 250_000 chars.
file: `harness/cb_common.py`
> H_CAP = 250_000
file: `harness/cb_common.py`
>     """E2 serialization: 4000/500 per-block caps, then the overall tail cap."""

### 9. technique: Credential redaction for released agent traces replaces each secret with one deterministic alphabetic token everywhere, so redaction cannot create spurious numeric matches against literal atoms.
file: `scripts/prepare_data.py`
>         # Alphabetic identifiers avoid introducing accidental numeric matches
>         # for the benchmark's literal PR-number atoms.
>         alphabetic = digest.translate(str.maketrans("0123456789abcdef", "abcdefghijklmnop"))
