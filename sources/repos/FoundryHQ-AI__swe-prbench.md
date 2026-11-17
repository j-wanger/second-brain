---
repo: FoundryHQ-AI__swe-prbench
url: https://github.com/FoundryHQ-AI/swe-prbench
commit: 379f0bfd8978a1734cd8399e115d04d4fdceeb89
studied: 2026-11-16
files_read: [README.md, RUBRIC.md, pipeline_version.txt, eval_harness/README.md, eval_harness/COMMANDS.md, eval_harness/runner.py, eval_harness/judge.py, eval_harness/scorer.py, eval_harness/assembler.py, eval_harness/matching.py, eval_harness/loader.py, eval_harness/cross_judge_validation.py]
---
SWE-PRBench is the evaluation harness for a benchmark of AI code review: a model reviews a real pull request under one of three context configurations, and an LLM judge compares each review comment against the human reviewers' comments on that PR. The dataset lives on Hugging Face, not in this repo.

## Items

### 1. finding: On 100 PRs judged by GPT-5.2, top overall scores are low (Claude Haiku 4.5 0.153, Sonnet 4.6 0.152, DeepSeek V3 0.150); Llama 3.3 70B scores 0.079
file: `README.md`
> | Rank | Model | Overall (s̄) | DR_A | FPR |
> |------|-------|-------------|------|-----|
> | 1 | Claude Haiku 4.5 | 0.153 | 0.306 | 0.346 |
> | 2 | Claude Sonnet 4.6 | 0.152 | 0.297 | 0.227 |
> | 3 | DeepSeek V3 | 0.150 | 0.312 | 0.315 |
file: `README.md`
> | 8 | Llama 3.3 70B | 0.079 | 0.223 | 0.417 |
>
> Evaluated on `evals/eval_100.json`. Judge: GPT-5.2. Pipeline: v0.4.1.
limits: 100-PR split, single judge (GPT-5.2) at temperature 0; the source says minor score variation across runs is expected because APIs are not deterministic at temperature 0; ground truth is only what human reviewers happened to raise.

### 2. finding: Giving the reviewer more context makes it worse: the ordering diff-only (A) > diff plus file content (B) > full context (C) is reported stable across runs and confirmed by cross-judge validation
file: `README.md`
> The two-tier ranking structure and A>B>C ordering are stable across runs and confirmed by cross-judge validation in the paper.
file: `eval_harness/loader.py`
>     "config_A_diff_only": "config_A",
>     "config_B_with_file_content": "config_B",
>     "config_C_full_context": "config_C",
limits: the per-config numbers are in the paper, not this repo; pipeline v0.4.1, GPT-5.2 judge; cross-judge sample size not stated in the README.

### 3. technique: Judge labels each agent comment CONFIRMED (same issue as a human), PLAUSIBLE (correct but not raised by humans) or FABRICATED (wrong or invented); missing from ground truth alone is explicitly not fabrication
file: `eval_harness/judge.py`
> - FABRICATED: The comment contains factual errors about what the code does,
>   references code that does not exist in the diff, or misidentifies the behavior
>   of the code. Not being in ground truth is NOT sufficient for FABRICATED.
file: `eval_harness/judge.py`
> Use your Step 1 results — do not classify independently:

### 4. technique: Overall score weights recall 0.4, precision 0.25, semantic alignment 0.15, actionability 0.10, efficiency 0.05, minus hallucination 0.25, redundancy 0.15, excess-plausible 0.10; zero comments scores 0; judge-parse fallback halves the score
file: `eval_harness/assembler.py`
>         (0.4 * float(scores.get("recall", 0.0)))
>         + (0.25 * float(scores.get("precision", 0.0)))
>         + (0.15 * float(scores.get("semantic_alignment", 0.0)))
>         + (0.10 * actionability)
>         + (0.05 * float(scores.get("efficiency", 0.0)))
>         - (0.25 * float(scores.get("hallucination_rate", 0.0)))
>         - (0.15 * float(scores.get("redundancy_penalty", 0.0)))
>         - (0.10 * float(scores.get("plausible_penalty", 0.0)))
file: `eval_harness/assembler.py`
>         overall = 0.0  # hard zero for no_attempt — no partial credit for not trying
file: `eval_harness/scorer.py`
>         plausible_penalty = max(0.0, ratio - 0.7)

### 5. technique: Judge sees the diff trimmed to 12000 chars, keeping whole file hunks ranked non-test first, then by changed lines plus 3× logic markers (if, return, error, timeout...)
file: `eval_harness/judge.py`
> def _build_structured_diff_snippet(diff_patch: str, max_chars: int = 12000) -> str:
>     chunks = _parse_diff_chunks(diff_patch)
>     # Prefer implementation files and logic-rich hunks.
>     chunks.sort(
>         key=lambda c: (
>             c.get("is_test", False),
>             -(int(c.get("lines_changed") or 0) + int(c.get("logic_markers") or 0) * 3),
>         ),
>     )
file: `eval_harness/judge.py`
>     logic_markers = sum(1 for marker in ("if ", "switch ", "case ", "return ", "error", "panic", "parse", "timeout", "duration") if marker in lowered)

### 6. technique: Judge matches are post-processed into a 1:1 agent-to-human pairing; leftover pairs above an embedding/location affinity of 0.3 are matched as a backup, so one human issue cannot be credited twice
file: `eval_harness/matching.py`
>     sim_threshold = 0.3
>
>     # Stage 1 (primary): preserve judge-confirmed signal with 1:1 normalization.
file: `eval_harness/matching.py`
>     # Stage 2 (backup): semantic matching for remaining unmatched pairs.

### 7. technique: Judge agreement is checked by re-labelling comments one at a time with a second judge model on a stratified sample (8 Type1, 8 Type2, 4 Type3 PRs, seed 42)
file: `eval_harness/cross_judge_validation.py`
> Cross-judge validation: rerun only the judge (e.g. Claude Sonnet) per agent comment
> on a stratified PR sample, and compare labels to the existing primary judge (e.g. GPT-5.2).
file: `eval_harness/cross_judge_validation.py`
>     seed: int = 42,
>     n_type1: int = 8,
>     n_type2: int = 8,
>     n_type3: int = 4,

### 8. technique: Agent output that fails to parse gets one re-ask with a format-only suffix; a second failure is scored as no comments, false-positive rate 1.0 if any comments were emitted
file: `eval_harness/runner.py`
> AGENT_RETRY_SUFFIX = """
> Return ONLY a valid JSON array. No markdown, no prose.
file: `eval_harness/scorer.py`
>     if not bool(agent_output.parse_success):
>         return {
>             "detection_rate": 0.0,
>             "false_positive_rate": 1.0 if len(agent_output.comments) > 0 else 0.0,

### 9. instance: Task difficulty is defined by where the ground-truth issue lives: all in the diff, in unchanged code of changed files, or in a file outside the diff (unmeasured)
file: `RUBRIC.md`
> ### Type3_Latent_Candidate
>
> **At least one** ground-truth comment references a file **not** in the diff (`comment_file` not in `changed_files`).
