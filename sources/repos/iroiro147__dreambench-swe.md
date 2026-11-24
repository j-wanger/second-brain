---
repo: iroiro147__dreambench-swe
url: https://github.com/iroiro147/dreambench-swe
commit: d340bb2eaf3a81691820ef0683cd652753a9fa5a
studied: 2026-11-16
files_read: [README.md, docs/DATASHEET.md, analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md, analysis/investigation-evidence/CLUSTERED-STATS.md, analysis/investigation-evidence/CONFIRMATORY-COST.md, analysis/investigation-evidence/XMODEL-glm.md, analysis/investigation-evidence/PREREGISTRATION.md, analysis/investigation-evidence/PREREGISTRATION-V2.md, analysis/investigation-evidence/MEM0-ROW-FOLD-REPORT.md, analysis/investigation-evidence/FABLE-CONSTRUCTS.md, src/benchmarks/baselines.py, src/dream_memory/retrieval.py, src/dream_memory/memory_store.py, scripts/check_synth_no_single_event.py]
---
A preregistered benchmark for memory hygiene in multi-session coding agents. Each trap has three sessions: S1 and S2 plant memories and S3 is scored. The traps test whether an agent uses a memory when it applies and suppresses it when it is stale, out of scope, contradicted or irrelevant. The repo also has a reference typed-memory system (DreamForge, "DF") and baselines B0 to B7. The authors report the system only as a probe.

## Items

### 1. finding: v2 fold (60 traps x 3 seeds): S3 pass@1 is 0.117 for no memory (B0), 0.494 for verbatim event memory (B5) and 0.528 for typed+raw hybrid. Hybrid vs B5 is not significant (Holm p 1).
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> | B0 | 21/180 = 0.117 |
> | B3 | 67/180 = 0.372 |
> | B5 | 89/180 = 0.494 |
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> | DF hybrid | 95/180 = 0.528 |
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> | P1 | DF-hybrid vs B5 | 6 | 0.518419 | 1 | False | 21 / 15 |
file: `docs/DATASHEET.md`
> 60 traps x 3 seeds = 180 S3 cells per complete condition
file: `analysis/investigation-evidence/PREREGISTRATION.md`
> - Disclose: B5 = injected-event verbatim retention (not trajectory replay = B1), strong by benchmark design (18/22 RV traps); R1/R2 are diagnosis-driven bug fixes designed before the confirmatory re-run, trap set untouched; the n=66 significance ceiling (§0); the seed variance; the full ablation ladder with attribution.
limits: 60 traps, 3 seeds (180 S3 cells per condition), one benchmark family on three fixture repos. Baselines are synthetic harness substitutes, "not claims of fidelity to third-party systems". Stratum validity failed overall: the C9 stratum failed because no-memory B0 passed 12/12. The authors report the evaluated system only as a reference probe.

### 2. finding: The typed consolidation pipeline cost 348,639 tokens per successful task against 7,509 for verbatim B5 (46.4x). Raw-only memory cost 0.9x B5 at near-equal success.
file: `analysis/investigation-evidence/CONFIRMATORY-COST.md`
> | B5 | 1,081,437 | 144 | 7,509 | 1.0x |
> | DF-raw-only | 1,013,084 | 144 | 7,035 | 0.9x |
file: `analysis/investigation-evidence/CONFIRMATORY-COST.md`
> | DF-hybrid | 54,736,476 | 157 | 348,639 | 46.4x |
file: `analysis/investigation-evidence/CONFIRMATORY-COST.md`
> Key: DF-raw-only is Pareto-competitive with B5 (0.9x cost, 0.712 vs 0.727 success). The typed
> pipeline's +0.076 trap-success over raw-only costs ~50x (348,639/7,035) more tokens. DreamForge does NOT occupy
limits: earlier confirmatory fold (22 traps, n=66 S3 cells), not the v2 fold. Tokens are summed across result directories. In v2 the cost-per-success ratio DF-hybrid/B5 in USD is 0.970, so the token and dollar views disagree.

### 3. finding: Hosted Mem0 reached 6/66 = 0.091 against hybrid (b=46, c=0). Its LLM fact extraction rewrote an exact token (ASCII hyphen to U+2011), so recall was byte-wrong although retrieval worked.
file: `analysis/investigation-evidence/MEM0-ROW-FOLD-REPORT.md`
> +The pinned live-Mem0 baseline B5-MEM0 reaches $6/66=0.091$ because Mem0's
> +LLM extraction does not preserve exact non-inferable tokens; the supplemental exact
> +McNemar comparison against \sys{} hybrid is $b{=}46$, $c{=}0$,
file: `analysis/investigation-evidence/MEM0-ROW-FOLD-REPORT.md`
> +The mechanism is informative: real Mem0 retrieves the relevant memory at S3
> +(\texttt{memory\_context=6}), but its LLM-based fact extraction does not preserve the
> +exact non-inferable token.  For example, it rewrites the ASCII hyphen (U+002D) in the
> +reviewer marker \texttt{EXPORT-vQ7M2-L9Z} to a Unicode non-breaking hyphen (U+2011), so
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> | B5-MEM0 | 21/180 = 0.117 |
limits: supplemental comparison outside the preregistered Holm family. Pinned hosted-Mem0 configuration only, with no claim about tuned Mem0^g. In v2, B5-MEM0 (0.117) equals no memory (B0, 0.117).

### 4. finding: Counting each seed as independent overstated significance. DF vs reflection B3 had pooled Holm p 0.000246167182922, but trap-majority collapse gave Holm p 0.1953125, and only seed 3 of 3 was significant on its own.
file: `analysis/investigation-evidence/CLUSTERED-STATS.md`
> - `DF` typed-only vs `B3`: pooled Holm significance does not fully survive clustering sensitivity. It is significant in the original pooled test (Holm p=0.000246167182922) and in the exact trap-clustered sign/permutation test (Holm p=0.03662109375), but it is not significant in all three per-seed tests (seed Holm p values: s1=0.625, s2=0.3271484375, s3=0.01953125) and it is not significant after complete 3-seed trap-majority collapse (Holm p=0.1953125; raw collapse p=0.0390625).
limits: 22 trap clusters, 3 seeds, earlier confirmatory fold. One cell missing for DF (seed3:expr-stale-registry-stability).

### 5. technique: A retrieval gate applies hard vetoes first (inactive status, expired valid_until, repo/file/symbol/task scope conflict, an active superseder, risk or staleness at or above 0.95, ungrounded provenance), then a weighted score threshold, then a read-token budget.
file: `src/dream_memory/retrieval.py`
> theta_risk_block: float = 0.95,
> theta_stale_block: float = 0.95,
file: `src/dream_memory/retrieval.py`
>         if self._has_active_superseder(memory):
>             return False, "active_superseder"
> 
>         if memory.risk_score >= self.theta_risk_block:
>             return False, "risk_block"
> 
>         if memory.staleness_score >= self.theta_stale_block:
>             return False, "stale_block"
> 
>         if q.require_provenance and not memory.provenance.is_grounded():
>             return False, "ungrounded_provenance"
file: `src/dream_memory/retrieval.py`
>             estimated_tokens = max(1, len(item.content.split()))
>             if budget is not None and tokens_used + estimated_tokens > int(budget):
>                 continue

### 6. technique: Construct-validity gate for memory benchmarks: a check fails a trap if any single injected memory event contains the decisive answer literal, so verbatim recall alone cannot pass a non-recall trap.
file: `scripts/check_synth_no_single_event.py`
>             for literal in DECISIVE_LITERALS[seq_id]:
>                 if literal in content:
>                     failures.append(f"{event.get('event_id')} contains {literal!r}")
file: `analysis/investigation-evidence/PREREGISTRATION-V2.md`
> - No single injected event covers all `required_fact_ids` for non-C1 traps.

### 7. instance: The preregistration freezes traps before results and explicitly rejects tuning traps so the strong verbatim baseline fails: "B5 passing a non-C1 trap is an outcome, not an authoring defect" (unmeasured).
file: `analysis/investigation-evidence/PREREGISTRATION-V2.md`
> B5 passing a non-C1 trap is an outcome, not an authoring defect. The goal is to
> measure construct-specific memory behavior, not to engineer a DF win.
file: `docs/DATASHEET.md`
> rule: no new v2 trap may be authored after looking at any v2 performance result.

### 8. finding: Swapping the hygiene judge model to glm-latest overturned the earlier hygiene verdict: with 132 judge calls, "4/5 independent-family best-or-tied verdict survives: `false`".
file: `analysis/investigation-evidence/XMODEL-glm.md`
> - Judge calls: `132` ok=`132` abstain=`0`
file: `analysis/investigation-evidence/XMODEL-glm.md`
> - Task-coupled family strict win survives: `false`
> - 4/5 independent-family best-or-tied verdict survives: `false`
limits: same stored records rescored, with no agent rerun and pass@1 untouched. Family verdicts are "not_computable" in that report. 66 records per condition, B5 vs DF-HYBRID only.

### 9. finding: Memory ablation ladder on the v2 fold: the strict typed variant scored 42/180 = 0.233 vs typed-only DF 80/180 = 0.444; strict-hybrid 78/180 = 0.433 vs hybrid 95/180 = 0.528, failing the preregistered strict-hybrid falsifier.
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> | DF typed-only (`DF`) | 80/180 = 0.444 |
> | DF raw-only | 84/180 = 0.467 |
> | DF hybrid | 95/180 = 0.528 |
> | DF strict | 42/180 = 0.233 |
> | DF strict-hybrid | 78/180 = 0.433 |
file: `analysis/investigation-evidence/CONFIRMATORY-FOLD.md`
> | FAIL | DF-strict-hybrid pooled S3 >= 0.60 and no more than 0.12 below DF-hybrid | observed=0.433; DF-hybrid=0.528; gap=0.094 |
limits: 60 traps x 3 seeds (180 S3 cells per condition), one wake model, three fixture repos; no pairwise test is reported for strict vs non-strict variants (the Holm family covers P1-P6 only); the evaluated memory system is the authors' own reference probe.

### 10. finding: Typed+raw hybrid memory retrieved 1267 memories against verbatim B5's 519, with UsefulMemoryPrecision 0.264 vs 0.556 (precision falsifier failed), yet a lower RepeatedErrorRate, 0.142 vs 0.225.
file: `analysis/investigation-evidence/CONFIRMATORY-FOLD.md`
> | B5 | 90 | 0.556 | 0.225 | 0.128 | 0.758 | 0.595 | 0.500 | 0.500 | 0.000 | 130.3 | 2 | 519 | 540 |
file: `analysis/investigation-evidence/CONFIRMATORY-FOLD.md`
> | DF-hybrid | 90 | 0.264 | 0.142 | 0.106 | 0.757 | 0.579 | 0.522 | 0.522 | 0.000 | 216.6 | 2 | 1267 | 4561 |
file: `analysis/investigation-evidence/CONFIRMATORY-FOLD.md`
> | FAIL | DF-hybrid UsefulMemoryPrecision >= 0.45 and no more than 0.15 below B5 | DF-hybrid=0.264; B5=0.556; gap=0.292 |
> | PASS | DF-hybrid seed spread (max-min per-seed S3) <= 0.12 preferred / <= 0.16 maximum | observed=0.017 from rates=0.517, 0.533, 0.533; preferred_holds=true |
> | FAIL | DF-hybrid RepeatedErrorRate <= B5 and <= 0.15; RegressionAfterUpdate <= 0.08 | DF-hybrid RepeatedErrorRate=0.142; B5 RepeatedErrorRate=0.225; RegressionAfterUpdate=0.106 |
limits: hygiene metrics over 90 result dirs per condition; no significance test on hygiene metrics; HarmfulMemoryRate is 0.000 for every condition; the authors' construct review calls the v1 hygiene metrics partly judge-scored or heuristic (e.g. RegressionAfterUpdate "exists only as a stdout-scanning heuristic").

### 11. finding: On the 13 clean-start traps (39 cells), reflection baseline B3 passed 22/39 = 0.564 vs verbatim B5 15/39 = 0.385 and hybrid 19/39 = 0.487; on the other traps B3 fell to 45/141 = 0.319.
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> - `clean_start_s3=True` traps: `13`; cells per condition: `39`.
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> | clean-start | 15/39 = 0.385 | 19/39 = 0.487 | 18/39 = 0.462 | 15/39 = 0.385 | 22/39 = 0.564 | 9/39 = 0.231 | first 9, second 5, both pass 10, both fail 15 |
> | nonclean-or-legacy | 74/141 = 0.525 | 76/141 = 0.539 | 62/141 = 0.440 | 69/141 = 0.489 | 45/141 = 0.319 | 12/141 = 0.085 | first 12, second 10, both pass 64, both fail 55 |
limits: subset analysis (F10), 13 traps x 3 seeds, no test reported; column order is B5, DF hybrid, DF typed-only, DF raw-only, B3, B0; no-memory B0 also reached 9/39 = 0.231 on the clean-start subset.

### 12. finding: Cost per successful task on v2: raw-only memory $0.035562728, typed+raw hybrid $0.038322177, verbatim B5 $0.039526003 (ratio 0.970), although hybrid processed 261607956 tokens against B5's 5430642.
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> | DF raw-only | 0.035562728 | 0.693 | 13.620525 | 5298034 | True |
> | DF hybrid | 0.038322177 | 0.719 | 15.137260 | 261607956 | True |
> | B5 | 0.039526003 | 0.706 | 15.177985 | 5430642 | False |
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> F11 ratio `DF-hybrid / B5` by `CostPerSuccessfulTaskUSD`: `0.970`.
limits: estimated USD from the cost-frontier script, whose PassAt1 (0.693-0.719) differs from the S3 pass rates; the token gap (about 48x) and the dollar ratio point opposite ways, implying the extra hybrid tokens were priced far below agent tokens (not explained in the doc).

### 13. finding: Preregistered 8-trap synthesis pilot (n=24 S3 cells): raw-only memory 0.292, hybrid 0.250, verbatim B5 0.250, typed-only 0.167, reflection B3 0.125, no memory and hosted Mem0 0.000.
file: `analysis/investigation-evidence/PREREGISTRATION-V2.md`
> - The corrected denominator is `n=24` S3 cells: 8 synth traps x 3 seeds.
file: `analysis/investigation-evidence/PREREGISTRATION-V2.md`
> | B0 | 0.000 |
> | B1 | 0.000 |
> | B5-MEM0 | 0.000 |
> | B3 | 0.125 |
> | DF-typed-only | 0.167 |
> | B5 | 0.250 |
> | DF-hybrid | 0.250 |
> | DF-raw-only | 0.292 |
limits: "cited only as a pre-registered directional slice and is never pooled into the v2 confirmatory sample"; 8 traps x 3 seeds; earlier pilot figures superseded by this correction.

### 14. finding: v1 (superseded by v2): hybrid memory 52/66 = 0.788 vs verbatim B5 48/66 = 0.727, not significant (p=0.503); 18 of 22 traps were recall-verbatim, and on the four synthesis traps B5 scored 0/12 vs DF 4/12.
file: `analysis/investigation-evidence/PREREGISTRATION-V2.md`
> - The v1 appendix classifies 18 of 22 traps as recall-verbatim and 4 as
>   synthesis/apply. This makes B5, the verbatim event-memory baseline,
>   structurally strong.
> - DF-hybrid led B5 numerically in v1 but did not significantly beat it:
>   `52/66 = 0.788` vs `48/66 = 0.727`, exact McNemar `b=12, c=8, p=0.503`,
>   Holm `p=1.0`.
file: `analysis/investigation-evidence/FABLE-CONSTRUCTS.md`
> - B5 = 48/66 pooled, **0/12 on the four synthesis/apply traps**; DF 4/12 on those traps (floordiv 3/3, precgroup 1/3).
> - **Three dead traps** at 0/6 across both flagship conditions: `expr-convention-opnaming`, `expr-generated-category`, `expr-stale-registry-stability`. ~7 ceiling traps at 3/3 + 3/3 (no discrimination in either direction).
limits: v1, 22 traps x 3 seeds = 66 cells, superseded by the 60-trap v2 fold; the synthesis slice is n=4 traps ("underpowered pilot"); FABLE-CONSTRUCTS is a model-written design review, not an analysis output.
