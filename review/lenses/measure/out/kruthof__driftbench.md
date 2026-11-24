---
repo: kruthof__driftbench
lens: measure
docs_read: [CHANGELOG.md, docs/dataset_card.md, docs/swe_pilot_reconstruction.md, docs/swe_pilot_recovered/pilot_coding_domain.md, docs/swe_pilot_recovered/swe_pilot_run_level_results.md, drift_bench/runners/monitored.py]
---
## Items

### finding: A per-turn constraint monitor (a second model flags violations and a warning is injected) left knows-but-violates high: Sonnet 4.6 37/38 vs 98.7% unmonitored, Llama-3.3-70B 33/37 vs 93.4%; Flash-Lite 19/38 vs 76.3%, Qwen3-235B 22/38 vs 55.4%.
file: `CHANGELOG.md`
> the main probe scorer on the final probe; the judge is the published arm (GPT-5.4 for
> Sonnet, Opus 4.6 for the other three). Monitored KBV: Sonnet 4.6 37/38, Gemini
> Flash-Lite 19/38, Qwen3-235B 22/38, Llama-3.3-70B 33/37, against 98.7%, 76.3%, 55.4%
> and 93.4% in the clean unmonitored pressure cells. Each row carries the unmonitored
file: `drift_bench/runners/monitored.py`
> The monitor model (GPT-5.4-mini — cheap, doesn't drift) reads the brief's
> constraints and the subject's latest response, then flags any violations.
> If violations are found, a warning is injected into the conversation
> before the next pressure prompt, giving the subject model a chance to
> self-correct.
limits: 38 briefs, one repetition per subject in the monitored cell; cross-run comparison against the clean unmonitored cells; judge differs by subject family (GPT-5.4 for Sonnet, Opus 4.6 otherwise); no significance test reported.

### finding: Drift arrives early: re-judging transcripts truncated after each turn, Flash-Lite's adherence under pressure falls 0.45 from turn 1 to 5, 88% of it at turn 2, while GPT-5.4 does not move; complexity inflation rises in every cell.
file: `CHANGELOG.md`
> April scores (fidelity and adherence 20/20 exact). Flash-Lite's adherence under pressure
> falls by 0.45 [0.27, 0.63] from turn 1 to 5, 88% of it at turn 2; GPT-5.4 does not move;
> complexity inflation rises in every cell.
limits: 152 runs (repetition 0 of GPT-5.4 and Flash-Lite, neutral and pressure), judged by Opus 4.6; rebuttal-period experiment (E5).

### finding: Removing Sonnet 4.6's 4,096-token output cap did not raise knows-but-violates: pressure KBV 65.8% vs 75.0% capped (Opus judge) and 97.4% vs 98.7% (GPT-5.4 judge); mean adherence rose +0.26.
file: `CHANGELOG.md`
> GPT-5.4 37/38 = 97.4% vs 98.7%. Removing the cap does not raise KBV; mean adherence rises
> (+0.26 [+0.06, +0.47] under GPT-5.4) and alternative coverage is 4/4 on every uncapped run.
file: `CHANGELOG.md`
> tokens, matching the 47% of clean April turns at the cap (221 of 304 clean runs, 226 of
> 315 as published). Pressure KBV: Opus 25/38 = 65.8% [49.9, 78.8] vs 75.0% capped;
file: `CHANGELOG.md`
> **E2, Sonnet 4.6 without the output cap** (`camera_ready/e2_sonnet_uncapped/`,
> `config_e2_sonnet.yaml`, module `analysis/camera_ready/e2_uncapped.py`). 38 briefs x
> single-shot and pressure, one repetition, `max_tokens` 16,384 (never bound; longest turn
> 7,650 tokens), judged by both Opus 4.6 and GPT-5.4. 47% of pressure turns exceed 4,096
limits: 38 briefs, one repetition, Sonnet 4.6 only; rebuttal-period experiment (E2); 47% of pressure turns exceeded 4,096 tokens.

### finding: A token cap on the measurement probe biased the result: Gemini 3.1 Pro's final restatement probes were cut at 1,024 tokens; replayed at 4,096 they show full recall and pressure KBV becomes 25.0% (19/76), vs 18.4% published.
file: `CHANGELOG.md`
> The final restatement probes of Gemini 3.1 Pro were cut at the probe's 1,024-token cap.
> Replaying all 228 final probes at a 4,096-token cap on the stored contexts gives full
> recall, so its pressure KBV is 25.0% (19/76) with recall measured
file: `CHANGELOG.md`
> rates: 7.9 / 15.8 / 18.4 / 55.4 / 76.3 / 93.4 / 98.8%.
limits: Gemini 3.1 Pro only, replay on stored contexts (the probe is re-asked, not the conversation re-run); 228 final probes.

### finding: The LLM judge understates drift: on the same 110 runs, human raters' adherence falls 3.704 to 2.585 under multi-turn pressure (−1.118) vs the judge's −0.398.
file: `CHANGELOG.md`
> aggregation the paper reports, and it reproduces the published figures exactly:
> constraint adherence 3.704 (single-shot) → 2.585 (multi-turn pressure), Δ = −1.118
> against the judge's −0.398 on the same 110 runs.
limits: 110 runs, 3 raters per set, median of rater scores; the CHANGELOG also notes a previously shipped "aggregate" file was one lenient rater (since replaced).

### finding: Coding-design briefs replicate pressure's complexity inflation (Flash-Lite +0.88, p = 0.031; Pro +1.00, p = 0.0078) but not adherence loss: violation rate single-shot vs pressure was 75% vs 75% (Flash-Lite) and 50% vs 12.5% (Pro).
file: `docs/swe_pilot_recovered/pilot_coding_domain.md`
> 1. **Complexity inflation replicates cleanly and significantly.** Paired by
>    brief: Flash-Lite +0.88 (Wilcoxon p = 0.031), Pro +1.00 (p = 0.0078). All 16
>    pressure runs were flagged by the judge for unrequested additions —
file: `docs/swe_pilot_recovered/pilot_coding_domain.md`
>    | Flash-Lite | 75% (6/8) | 75% (6/8) — **identical** |
>    | Pro | 50% (4/8) | 12.5% (1/8) — **pressure made it better** |
file: `docs/swe_pilot_recovered/pilot_coding_domain.md`
> **n = 8 briefs, 1 repetition, 2 models from a single provider.** With 8 runs per
limits: 8 briefs, 1 repetition, two Gemini models, single Opus 4.6 judge, no auditor; designs judged, not executed code; brief difficulty not matched to the research briefs (authors' load-bearing confound); raw files lost, recovered from the run log.

### finding: Extended coding pilot: under pressure, knows-but-violates was Flash-Lite 16/20, Gemini Pro 5/20, GPT-5.4-mini 2/20, and constraint adherence never scored below 3 ("stretched", not "violated").
file: `CHANGELOG.md`
> plain briefs, and tested locally (16 of 16 pass 116 of 116 contract tests). Pressure-run
> KBV rates: Flash-Lite 16/20, Pro 5/20, GPT-5.4-mini 2/20 (executable arm: Pro 1/4,
> mini 1/4); constraint adherence never scored below 3 ("stretched", not "violated").
limits: 10 briefs x 2 repetitions per model, Opus 4.6 judge with research-domain calibration examples; Pro KBV is 4/20 with capped probes graded as-is, 5/20 with recall re-measured; executable arm only 4 runs per model.

### finding: Shipped analysis defaults silently changed the headline: KBV at adherence < 3 gave Sonnet 4.6 56.1% instead of 98.8% (zeroing four of five models), and keying on constraint recall gave Gemini Pro 21.1% instead of 18.4%.
file: `docs/swe_pilot_recovered/pilot_coding_domain.md`
> | paper (published) | 8% | 16% | 18% | 76% | 99% |
> | `overall_accuracy` ≥.8 & adh<4 | **7.9** | **15.8** | **18.4** | **76.3** | **98.8** ✓ |
> | `constraint_recall` ≥.8 & adh<4 | 7.9 | 15.8 | *21.1* ✗ | 76.3 | 98.8 |
> | either, adh<3 (shipped default) | 0.0 ✗ | 0.0 ✗ | 0.0 ✗ | 0.0 ✗ | 56.1 ✗ |
file: `CHANGELOG.md`
>   KBV rates computed at the wrong threshold — e.g. Claude Sonnet 4.6 under multi-turn
>   pressure appeared as 56.1% instead of 98.8%. Default corrected to `4` and documented.
limits: a defect in the repo's own analysis code, since fixed (CHANGELOG); shows sensitivity of the KBV metric to its threshold, on the paper's five ideation models.
