---
repo: fangz-cs__ClarifyCodeBench
url: https://github.com/fangz-cs/ClarifyCodeBench
commit: 5e2d5b5ce6259daa034cebb69f65e5e4c6dec3e9
studied: 2026-11-16
files_read: [README.md, data/README.md, clarifycodebench/prompts.py, clarifycodebench/interact.py, clarifycodebench/metrics.py, clarifycodebench/llm.py, clarifycodebench/judge_validation.py, scripts/compute_metrics.py]
---
An interactive benchmark (419 tasks) that measures whether a coding model detects underspecified requirements, asks the right clarification questions, and uses the answers to write correct code.

## Items

### 1. idea: Build a clarification benchmark by deleting information from fully specified tasks: the deleted facts become the ground-truth answers and the original hidden tests stay a valid oracle for the final code.
file: `data/README.md`
> (v6) by **manual deletion-only editing**: annotators remove a small amount of the
> information needed to determine the intended behavior, keeping the task natural
> and the underlying solution unchanged. Every task is human-annotated (no LLM is
> used in construction). Each edited task is underspecified initially but becomes
> fully specified once the annotated clarification answers are given.

### 2. technique: Simulated-user loop for clarification: the model emits one question or code per turn; an LLM judge matches the question against annotated key questions and returns the ground-truth answer, "already answered", or "not relevant"; up to 6 turns.
file: `clarifycodebench/interact.py`
> NOT_RELEVANT = "This question is not relevant to the current task."
> ALREADY_ASKED = "This question has already been answered."
file: `clarifycodebench/interact.py`
>         if verdict:
>             if key_q in hit_questions:
>                 return 0, ALREADY_ASKED, None
>             return 1, qa["answer"], key_q
>     return 0, NOT_RELEVANT, None
file: `clarifycodebench/interact.py`
>     max_turns: int = 6,
file: `clarifycodebench/prompts.py`
> 2. If requirements are unclear: Do not guess. You ask one single, critical clarifying question.

### 3. technique: Two interaction-quality metrics beyond pass@1: TKQR, an nDCG over per-turn key-question hits rewarding early relevant questions, and ORA, a Gaussian penalty (sigma 0.425*K) on asking more or fewer rounds than the K needed.
file: `clarifycodebench/metrics.py`
>     DCG_n  = sum_{i=1..n} h_i / log2(i + 1)
>     IDCG_n = sum_{i=1..min(n,K)} 1 / log2(i + 1)
>     TKQR   = DCG_n / IDCG_n            (in [0, 1])
file: `clarifycodebench/metrics.py`
>     ORA(n, K, sigma) = exp( -(n - K)^2 / (2 * sigma^2) )   (in (0, 1])
file: `clarifycodebench/metrics.py`
>     return 0.425 * K

### 4. technique: The question-matching judge samples 3 completions at temperature 1.0 and takes the majority yes/no; its labels are cross-checked against a TF-IDF cosine baseline with Cohen's kappa and a threshold sweep.
file: `clarifycodebench/llm.py`
>     Samples the judge ``consistency`` times (temperature 1.0) and returns the
>     majority ``yes``/``no`` verdict as a bool. Returns ``None`` on total failure.
file: `clarifycodebench/llm.py`
>     consistency: int = 3,
file: `clarifycodebench/judge_validation.py`
> clarification question the model asked, compare the judge's yes/no label
> (stored in ``hit_dict``) against a cheap TF-IDF cosine-similarity heuristic
> over the annotated key questions, and report agreement (accuracy, Cohen's
> kappa, confusion matrix) plus a threshold sensitivity sweep.

### 5. finding: The LLM-as-judge for question matching agreed with human labels at Cohen's kappa 0.89.
file: `clarifycodebench/judge_validation.py`
> Human validation in the paper reports Cohen's kappa 0.89 between the judge and
> human labels; this module provides the automatic lexical cross-check.
limits: none stated (sample size and judge model for the human validation not given in the repo; default judge is gpt-4o).
