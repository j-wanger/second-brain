---
repo: ChongZZZZ__GEPA_MERGE
url: https://github.com/ChongZZZZ/GEPA_MERGE
commit: b481791ba69840a0a6d6cebc260ec96c919199a2
studied: 2026-11-16
files_read: [README.md, docs/SEED_RERUN_NOTES.md, docs/ADAPTIVE_MERGE_HISTORY.md, analysis/evolution/section4_paper_draft.md, experiments/analysis/MERGE_PROMPT_EVAL.md, experiments/analysis/FINDINGS_AND_NEXT_STEPS.md, results/analysis_output/forensics_v3/findings.md, results/analysis_output/variance_summary.txt, src/gepa/strategies/adaptive_merge.py]
---
A fork of the GEPA prompt optimizer plus results for a paper diagnosing when GEPA's "merge" operator (combining two evolved prompt candidates) helps versus reflective mutation, on DSPy multi-hop QA and IFBench with gpt-4.1-mini and Qwen3-8B.

## Items

### 1. finding: In GEPA, reflective mutation is 6.85x more efficient than merge in validation gain per metric call (+0.0137 vs +0.0020 per 1k calls); merge works as diversity injection rather than direct improvement.
file: `analysis/evolution/section4_paper_draft.md`
> | Operation | Mean step cost (metric calls) | Mean Δval | Δval per 1k metric calls |
> |-----------|------------------------------:|----------:|-------------------------:|
> | Reflect | 1,592 | +0.022 | **+0.0137** |
> | Merge | 906 | +0.002 | +0.0020 |
>
> Reflect is **6.85× more efficient than merge in Δval per cost**. Merge is cheaper per attempt (about half the metric calls of a reflect step), but its mean Δval is so close to zero that the per-cost ratio is dominated by reflect. Merge does not function as a cheap improvement channel; it functions as a *diversity-injection channel* whose value is realized only through downstream reflective descendants.
limits: Qwen3-8B Phase A only (1,300 candidates from 50 cells, 5 tasks x 10 configs x seed 0); file is a paper draft; the draft's own synthesis later says merge value is realized as the direct best candidate, not through descendants, which contradicts this passage.

### 2. finding: Reflection grows prompts monotonically: 99% of reflective mutations lengthen the prompt (median +1,750 chars per step); prompts grow 25-30x over a run, 170x on IFBench.
file: `analysis/evolution/section4_paper_draft.md`
> Reflect is overwhelmingly an *inflation* operation: 99% of reflective mutations make the prompt longer, with median +1,750 chars and a typical addition of 7 bullet points and several conditional clauses per step.
file: `analysis/evolution/section4_paper_draft.md`
> Across a full run, prompts grow 25-30× from seed on hotpotqa/hover/musique/2wiki, and **170× on IFBench** — a benchmark whose compound constraints invite the model to stack instruction handlers.
limits: Qwen3-8B Phase A, n=661 reflect and n=201 merge candidates, seed 0; draft.

### 3. finding: Capping the reflection LM at 2000 output tokens hurt: average test fell 3.46 pp vs NoMerge across 4 Qwen3-8B tasks, including on tasks where the cap never bound.
file: `analysis/evolution/section4_paper_draft.md`
> | Task | NoMerge | v2_first | v3_reflect_capped (max_tokens=2000) | Δ vs v2_first | Δ vs NoMerge |
file: `analysis/evolution/section4_paper_draft.md`
> | **avg**  | 45.74 | 45.30 | **42.28** | **−3.02** | **−3.46** |
file: `analysis/evolution/section4_paper_draft.md`
> - **HoVer / HotpotQA**: 0 truncations but still −5 to −9.67 pp — even when the cap doesn't bind, *cap-aware* reflection produces qualitatively worse mutations.
file: `analysis/evolution/section4_paper_draft.md`
> **This refutes the "control inflation" half of the original §4.5 takeaway.** Reflect inflation is not a pathology to be suppressed; it is GEPA's value channel.
limits: Qwen3-8B, 4 tasks x seed=0 only; the repo's own seed reruns show up to 16 pp swings between seeds on single cells, larger than these deltas.

### 4. finding: Validation-to-test correlation decides whether optimizer comparisons mean anything: Pearson r +0.89 on HotpotQA but −0.06 on HoVer, where val-greedy selection is effectively random with respect to test.
file: `analysis/evolution/section4_paper_draft.md`
> | HotpotQA | **+0.89** | **+0.92** | **YES** |
> | IFBench | −0.01 | +0.35 | NO |
> | HoVer | **−0.06** | **+0.04** | **NO** |
> | MuSiQue | +0.40 | +0.04 | NO |
file: `analysis/evolution/section4_paper_draft.md`
> These findings also clarify benchmark choice: tasks with low val/test correlation (e.g., HoVer on Qwen3-8B) cannot reliably distinguish optimization strategies via val-greedy candidate selection — gains reported there should carry uncertainty bands matching the val/test noise floor.
limits: qwen3-8b, n=10 cells per task; authors attribute HoVer's result to its binary metric and say gpt-4.1-mini on HoVer has usable signal.

### 5. finding: Turning off the merge plateau gate let 7 merges through instead of 1 and collapsed HoVer test from 43.0 to 1.67, as stacked overlong merged prompts broke Qwen3-8B's JSON output parsing.
file: `src/gepa/strategies/adaptive_merge.py`
>     #   v2 (plateau ON):  hotpotqa=51.0, ifbench=35.54, hover=43.0,  musique=51.67
>     #   v2.6 (plateau OFF): hotpotqa=51.0, ifbench=32.65, hover=1.67, musique=49.0
>     # Plateau OFF was 0/4 wins, 3/4 cells dropped 2.67–41.33 pp; hover
>     # collapsed catastrophically because plateau OFF allowed 7 accepted
>     # merges (vs 1 in plateau ON) which compounded into a corrupted prompt
>     # that broke test-time inference.
file: `analysis/evolution/section4_paper_draft.md`
> - Disabling plateau (v2.6) caused hover to collapse from 43.0 to 1.67 — too many merges stacked overlong prompts that broke qwen3-8b's JSON adapter at inference time.
limits: qwen3-8b, seed=0, 4 tasks.

### 6. finding: Prompt-level metrics, LLM-judge scores included, cannot predict which merges the optimizer accepts (ROC-AUC ≤ 0.58); the judge rated rejected merges slightly clearer (Cohen's d = −0.46).
file: `results/analysis_output/forensics_v3/findings.md`
> **Prompt-level forensic metrics cannot predict GEPA's accept/reject
> decisions.** Across 17 metrics covering lexical, lineage, semantic, and
> LLM-judge axes, none meaningfully separate accepted from rejected merges.
> Five nested logistic models confirm: ROC-AUC ≤ 0.58 for any combination
> of prompt-level features (random = 0.5).
file: `results/analysis_output/forensics_v3/findings.md`
> A surprising secondary finding: **LM-judge clarity and specificity are
> slightly *higher* on rejected merges than accepted** (Cohen's d = −0.46
> in the balanced subset, p < 0.05). The LM judge is mis-aligned with
> GEPA's behavioral gate.
file: `results/analysis_output/forensics_v3/findings.md`
> - **Accepted-deterministic:** 213 merges (`original` 111 + `combine_all` 102)
> - **Recovered rejected-deterministic:** 52 merges (`original` 22 + `combine_all` 30)
limits: 213 accepted vs 52 recovered rejected merges; 26 summarize_before rejections excluded (not recoverable); pupa excluded; GroupKFold(5) by cell; acceptance gate is GEPA's subsample score, so this measures agreement with that gate, not with test quality.

### 7. finding: The seed-0 headline "5/5 wins vs NoMerge" for adaptive merge on GPT shrinks under 3 seeds: HotpotQA's +3.66 becomes −2.66 and +0.00 on seeds 1 and 2 (mean +0.33, std 3.17).
file: `analysis/evolution/section4_paper_draft.md`
> **5/5 wins vs NoMerge; +1.94 pp avg lift.**
file: `results/analysis_output/variance_summary.txt`
> hotpotqa   adaptive        63.33  58.67  53.67     +3.66  -2.66  +0.00     +0.33  3.17
file: `docs/SEED_RERUN_NOTES.md`
> 1. **Seed noise is non-trivial**: 4 cells move ≥6pp between seeds (hotpotqa_orig_plat −8.33, musique_nomerge −10, musique_orig_imm **+16**, musique_sum_imm −7.33).
limits: 3 seeds (0, 1, 2), some cells missing seeds; 300-example held-out test sets; the paper draft's 5/5 claim is seed=0 only; multi-seed means for adaptive on gpt stay positive on all 5 tasks but with std of roughly 0.5 to 3.2 pp.

### 8. technique: Merge is admitted only after a warmup fraction, a minimum Pareto-frontier size of 3, and a score plateau (no best-score gain over the last 3 calls); merge pairs are ranked by complementary correctness (examples only one parent solves).
file: `src/gepa/strategies/adaptive_merge.py`
>     use_plateau_gate: bool = True
>     plateau_window: int = 3
>     plateau_eps: float = 0.0
file: `src/gepa/strategies/adaptive_merge.py`
>     min_frontier_size: int = 3
file: `src/gepa/strategies/adaptive_merge.py`
>     a_only = sum(1 for k in common if corr_a[k] == 1 and corr_b[k] == 0)
>     b_only = sum(1 for k in common if corr_b[k] == 1 and corr_a[k] == 0)
>     return (a_only + b_only) / len(common)

### 9. instance: Merge outcomes are classified at the prompt level as shuffle, compositional or lossy, since equal scores can hide information loss; cheap lexical and lineage checks run by default, embedding and LLM-judge checks only on request (unmeasured).
file: `experiments/analysis/MERGE_PROMPT_EVAL.md`
> Steps 1-3 are zero-cost and run by default. Steps 4-5 are opt-in
> because they require a model (sentence-transformers / OpenRouter).
> The tiered design lets us iterate quickly on cheap signals and
> escalate only when the cheap ones leave a question open.
