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
