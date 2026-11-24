---
repo: iroiro147__dreambench-swe
lens: measure
docs_read: [analysis/investigation-evidence/CONFIRMATORY-FOLD.md, analysis/investigation-evidence/FABLE-CONSTRUCTS.md, analysis/investigation-evidence/PREREGISTRATION-V2.md, analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md, docs/DATASHEET.md]
---
## Items

### finding: Memory ablation ladder on the v2 fold: the strict typed variant scored 42/180 = 0.233 vs typed-only DF 80/180 = 0.444; strict-hybrid 78/180 = 0.433 vs hybrid 95/180 = 0.528, failing the preregistered strict-hybrid falsifier.
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> | DF typed-only (`DF`) | 80/180 = 0.444 |
> | DF raw-only | 84/180 = 0.467 |
> | DF hybrid | 95/180 = 0.528 |
> | DF strict | 42/180 = 0.233 |
> | DF strict-hybrid | 78/180 = 0.433 |
file: `analysis/investigation-evidence/CONFIRMATORY-FOLD.md`
> | FAIL | DF-strict-hybrid pooled S3 >= 0.60 and no more than 0.12 below DF-hybrid | observed=0.433; DF-hybrid=0.528; gap=0.094 |
limits: 60 traps x 3 seeds (180 S3 cells per condition), one wake model, three fixture repos; no pairwise test is reported for strict vs non-strict variants (the Holm family covers P1-P6 only); the evaluated memory system is the authors' own reference probe.

### finding: Typed+raw hybrid memory retrieved 1267 memories against verbatim B5's 519, with UsefulMemoryPrecision 0.264 vs 0.556 (precision falsifier failed), yet a lower RepeatedErrorRate, 0.142 vs 0.225.
file: `analysis/investigation-evidence/CONFIRMATORY-FOLD.md`
> | B5 | 90 | 0.556 | 0.225 | 0.128 | 0.758 | 0.595 | 0.500 | 0.500 | 0.000 | 130.3 | 2 | 519 | 540 |
file: `analysis/investigation-evidence/CONFIRMATORY-FOLD.md`
> | DF-hybrid | 90 | 0.264 | 0.142 | 0.106 | 0.757 | 0.579 | 0.522 | 0.522 | 0.000 | 216.6 | 2 | 1267 | 4561 |
file: `analysis/investigation-evidence/CONFIRMATORY-FOLD.md`
> | FAIL | DF-hybrid UsefulMemoryPrecision >= 0.45 and no more than 0.15 below B5 | DF-hybrid=0.264; B5=0.556; gap=0.292 |
> | PASS | DF-hybrid seed spread (max-min per-seed S3) <= 0.12 preferred / <= 0.16 maximum | observed=0.017 from rates=0.517, 0.533, 0.533; preferred_holds=true |
> | FAIL | DF-hybrid RepeatedErrorRate <= B5 and <= 0.15; RegressionAfterUpdate <= 0.08 | DF-hybrid RepeatedErrorRate=0.142; B5 RepeatedErrorRate=0.225; RegressionAfterUpdate=0.106 |
limits: hygiene metrics over 90 result dirs per condition; no significance test on hygiene metrics; HarmfulMemoryRate is 0.000 for every condition; the authors' construct review calls the v1 hygiene metrics partly judge-scored or heuristic (e.g. RegressionAfterUpdate "exists only as a stdout-scanning heuristic").

### finding: On the 13 clean-start traps (39 cells), reflection baseline B3 passed 22/39 = 0.564 vs verbatim B5 15/39 = 0.385 and hybrid 19/39 = 0.487; on the other traps B3 fell to 45/141 = 0.319.
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> - `clean_start_s3=True` traps: `13`; cells per condition: `39`.
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> | clean-start | 15/39 = 0.385 | 19/39 = 0.487 | 18/39 = 0.462 | 15/39 = 0.385 | 22/39 = 0.564 | 9/39 = 0.231 | first 9, second 5, both pass 10, both fail 15 |
> | nonclean-or-legacy | 74/141 = 0.525 | 76/141 = 0.539 | 62/141 = 0.440 | 69/141 = 0.489 | 45/141 = 0.319 | 12/141 = 0.085 | first 12, second 10, both pass 64, both fail 55 |
limits: subset analysis (F10), 13 traps x 3 seeds, no test reported; column order is B5, DF hybrid, DF typed-only, DF raw-only, B3, B0; no-memory B0 also reached 9/39 = 0.231 on the clean-start subset.

### finding: Cost per successful task on v2: raw-only memory $0.035562728, typed+raw hybrid $0.038322177, verbatim B5 $0.039526003 (ratio 0.970), although hybrid processed 261607956 tokens against B5's 5430642.
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> | DF raw-only | 0.035562728 | 0.693 | 13.620525 | 5298034 | True |
> | DF hybrid | 0.038322177 | 0.719 | 15.137260 | 261607956 | True |
> | B5 | 0.039526003 | 0.706 | 15.177985 | 5430642 | False |
file: `analysis/investigation-evidence/V2-ANALYSIS-20260708T065236Z.md`
> F11 ratio `DF-hybrid / B5` by `CostPerSuccessfulTaskUSD`: `0.970`.
limits: estimated USD from the cost-frontier script, whose PassAt1 (0.693-0.719) differs from the S3 pass rates; the token gap (about 48x) and the dollar ratio point opposite ways, implying the extra hybrid tokens were priced far below agent tokens (not explained in the doc).

### finding: Preregistered 8-trap synthesis pilot (n=24 S3 cells): raw-only memory 0.292, hybrid 0.250, verbatim B5 0.250, typed-only 0.167, reflection B3 0.125, no memory and hosted Mem0 0.000.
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

### finding: v1 (superseded by v2): hybrid memory 52/66 = 0.788 vs verbatim B5 48/66 = 0.727, not significant (p=0.503); 18 of 22 traps were recall-verbatim, and on the four synthesis traps B5 scored 0/12 vs DF 4/12.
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
