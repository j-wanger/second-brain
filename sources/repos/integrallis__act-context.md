---
repo: integrallis__act-context
url: https://github.com/integrallis/act-context
commit: fd115351d0ab742993aa5d7006f1369fb15b6e74
studied: 2026-11-16
files_read: [README.md, paper/main.tex, experiments/resolve/README.md, experiments/resolve/results/ANALYSIS.md, experiments/resolve/edit_patch_v2.py, experiments/resolve/arms_v2.py, experiments/sequence_slice/README.md, experiments/sequence_slice/results/ANALYSIS.md, experiments/probe_regrade/README.md, experiments/probe_regrade/results/ANALYSIS.md, src/dhcm_ng/context_arms.py]
---
Research artifact for a paper on what context a coding agent needs to edit code: oracle localization held fixed, representation of the surrounding code varied, scored by real SWE-bench Verified resolution, with pre-registered hypotheses and an audited rig.

## Items

### 1. finding: Rendering non-edited code as class skeletons/signatures resolved no more than replacing it with one-line "omitted" placeholders (23/70 vs 25/70, McNemar p=0.754); whole files resolved 19/70 at 25426.3 vs 6876.0 mean context tokens.
file: `experiments/resolve/results/ANALYSIS.md`
> | oracle_full | 19/70 | 0.271 | [0.18, 0.39] | 25426.3 | 1.0 |
> | oracle_tier | 23/70 | 0.329 | [0.23, 0.44] | 8629.1 | 1.0 |
> | oracle_keep_drop | 25/70 | 0.357 | [0.26, 0.47] | 6876.0 | 1.0 |
file: `experiments/resolve/results/ANALYSIS.md`
> | oracle_tier vs oracle_keep_drop | 4 | 6 | 10 | 0.754 |
file: `src/dhcm_ng/context_arms.py`
> if rung == "drop":
>         return f"# {node.kind.value} {node.name} (omitted)"
limits: N=70 multi-file SWE-bench Verified instances; Claude Sonnet 4.6, single-shot, T=0, oracle localization (compressed arms encode gold edit locations, "oracle ceilings, not deployable policies"); keep/drop vs full p=0.070 not claimed significant; tiers tested are only "the thin end of the structured-artifact family"; single language (Python), single model family.

### 2. finding: Cost-normalized, compressed context costs about 19K context tokens per resolved issue versus 94K for whole files, i.e. 3 to 3.7x fewer tokens at equal or better resolve rate.
file: `paper/main.tex`
> \textbf{(2) Compressed context resolves at least as well as whole files at $3$--$3.7\times$ fewer
> tokens.} Both compressed arms are nominally above full; keep/drop vs.\ full is marginal
> ($p{=}0.07$) and we do not claim significance. On cost-normalized terms the gap is clear:
> $19{,}300$ context tokens per resolve vs.\ $93{,}700$ (Figure~\ref{fig:powered}).
file: `README.md`
> compressed context matches whole files at a third of the tokens — a resolved issue for 19K context
> tokens instead of 94K. Along the way it measures a noise floor the field should know about:
limits: same N=70 single-shot oracle regime; headline tokens are a cl100k GPT-BPE proxy ("Ratios are robust; absolutes differ"); compressed-vs-full mixes compression with location hinting.

### 3. idea: Report cost-efficiency as tokens per resolved task (total tokens / tasks solved), not resolve rate divided by mean tokens, which rewards shrinking context on tasks never solved.
file: `paper/main.tex`
> summarized as \emph{tokens per resolve} $=$ total context tokens / instances resolved. We do not
> divide resolve by mean tokens: that ratio rewards an arm for shrinking context on instances it
> never solves.

### 4. finding: Temperature-0 API inference is not deterministic: a byte-identical keep/drop rerun resolved 23/70 vs 25/70 with 6 instances differing, about 9% of per-instance outcomes flipping.
file: `paper/main.tex`
> the byte-identical protocol (temperature 0, same model alias, same prompts): it resolved $23/70$
> vs.\ the original $25/70$, with a symmetric difference of \textbf{6 instances}. Temperature-0 API
> inference is not deterministic; ${\sim}9\%$ of per-instance outcomes flip between identical runs.
limits: one rerun pair, N=70, Claude Sonnet 4.6 via an undated alias ("the API exposes no dated snapshot or seed"); the authors attribute it to "model/temporal drift".

### 5. finding: On 45 test-minted behavioral probes from held-out repos, source answered 27/45 while 180-token summaries answered 4/45 whether written by a 3B model or a frontier model; signatures 6/45.
file: `experiments/probe_regrade/results/ANALYSIS.md`
> | source | 27/45 | 0.600 | [0.45, 0.73] | 1123.7 |
> | summary_qwen3b | 4/45 | 0.089 | [0.04, 0.21] | 180.1 |
> | summary_frontier | 4/45 | 0.089 | [0.04, 0.21] | 164.9 |
> | signature | 6/45 | 0.133 | [0.06, 0.26] | 212.1 |
file: `experiments/probe_regrade/results/ANALYSIS.md`
> **Inter-judge agreement:** 0.944 raw; Cohen's kappa = 0.839 (openai vs claude, 180 gradings).
limits: 15 classes from seaborn/pylint/pytest, one language; independent judge gpt-4o-mini; the README headline (3/45 vs 30/45) is the superseded T=0.2 run, corrected to these numbers; paper also says "probe cells are single draws at $T{=}1$" while stating T=0 throughout; own-code circular protocol inflated source accuracy "1.00 to 0.600".

### 6. finding: Appending a deterministic AST-derived call-sequence slice (mean 215 tokens) to keep/drop context was directionally positive but not significant: 26/70 vs 23/70, McNemar 4 vs 1, p = 0.3750.
file: `experiments/sequence_slice/results/ANALYSIS.md`
> | oracle_seq | 26/70 | 0.371 | [0.27, 0.49] | 7091.9 |
> | oracle_keep_drop | 23/70 | 0.329 | [0.23, 0.44] | 6876.0 |
>
> **H3 (seq > keep/drop), exact McNemar:** seq-only 4, kd-only 1, p = 0.3750
file: `experiments/sequence_slice/results/ANALYSIS.md`
> Instances with a non-empty slice: 65/70; mean slice size 215.5 tok.
limits: N=70, pre-registered; "at $N{=}70$ it supports no claim"; gap is within the measured ~9% run noise.

### 7. technique: Model emits SEARCH/REPLACE blocks; a deterministic builder requires a unique match, tolerates trailing whitespace, creates files from empty SEARCH, and feeds per-edit failure reasons back for up to 2 retry rounds.
file: `experiments/resolve/edit_patch_v2.py`
>   - ambiguity: a SEARCH matching more than once is now a FAILURE (status "ambiguous"), not a
>     silent first-occurrence edit.
file: `experiments/resolve/edit_patch_v2.py`
>             res(e, "ambiguous", f"SEARCH matches {n} locations in {rel} — extend it with "
>                                 f"surrounding lines so it matches exactly once")
file: `experiments/resolve/README.md`
> | 4 | **Edit retry loop** (≤2 feedback rounds on no-match/ambiguous/no-file) via `edit_patch_v2.py`; failures no longer silently dropped | B5/E4 |

### 8. finding: Model-authored unified diffs failed to apply on 7 of 9 development attempts, motivating deterministic diff construction from SEARCH blocks.
file: `paper/main.tex`
> \textbf{Deterministic patches} remove the main confound of LLM-authored diffs: in development
> testing, model-authored unified diffs failed to apply on 7 of the 9 attempts; the
limits: 9 attempts, development testing only.

### 9. technique: Before any run, verify per arm and instance that every gold hunk's pre-image appears verbatim in the rendered context, so failures from inexpressible edits are separated from representation effects.
file: `experiments/resolve/arms_v2.py`
>   - coverage instrumentation: hunk_preimages() + coverage_report() verify, per arm x instance, that
>     every gold hunk's pre-image text appears verbatim (rstrip-tolerant) in the rendered context, so
>     the analysis can be conditioned on expressibility instead of assuming it.

### 10. finding: An earlier `context[:50000]` truncation blinded only the whole-file arm (23/30 instances exceeded it), producing a spurious "compressed beats full" pilot result.
file: `experiments/resolve/README.md`
> | 1 | **No truncation** (was `context[:50000]`, which blinded ONLY `oracle_full` — 23/30 of the v1 sample exceeded it; the pilot's "compressed ≥ full" was this artifact) + no issue truncation; real sizes logged | B1 |
limits: v1 pilot sample of 30; reported as an audit finding, superseded by v2.
