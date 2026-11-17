---
repo: Adkid-Zephyr__resolution-audit
url: https://github.com/Adkid-Zephyr/resolution-audit
commit: aaf8b632e72ee807d89e72277ae6bd76b54e28d7
studied: 2026-11-16
files_read: [README.md, analysis/p0_neff_gate.py, analysis/p3_final.py, analysis/p5_factorial.py, analysis/p6_convergence.py, analysis/p8_figures_v2.py, analysis/p9_tiers_robust.py, analysis/p10_irt_annotations.py, analysis/p11_what_would_it_take.py, analysis/p2c_reliability.py, analysis/fig2_redesign.py, analysis/fig4_redesign.py, release/tiers_verified_top30.csv, release/factorial_design.csv]
---
Reproduction package for a paper ("Coding Agents Have Converged") that re-analyses the public per-instance SWE-bench results to ask how many benchmark instances actually discriminate between top coding-agent submissions, and whether adjacent leaderboard entries are statistically separable.

## Items

### 1. idea: A benchmark's effective sample size is relative to the systems compared: instances every system solves or none solves carry no information about their ordering, yet sit in every score's denominator
file: `analysis/p0_neff_gate.py`
> n_eff (effective discriminating sample size) is defined RELATIVE TO A
> COMPARISON SET S of systems:
>     n_eff(S) = |{tasks solved by at least one system in S and not by all}|
> Tasks solved by everyone or by no one carry zero information about the
> ordering of S, yet they sit in the denominator of every reported score.

### 2. finding: Among the top 10 SWE-bench Verified submissions, 285 of 500 instances are solved by all, 51 by none, leaving 164 informative instances
file: `analysis/fig2_redesign.py`
> assert (n_all, n_none, len(informative)) == (285, 51, 164)
file: `analysis/fig2_redesign.py`
> """Fig 2 redesign v2 — high-information solve matrix (SWE-bench Verified, top-10).
>
> Single axes: [compressed 285 all-solved block | 164 informative matrix | 51 none block]
> Top heat strip: solve count across ALL 134 submissions (difficulty gradient).
file: `analysis/p0_neff_gate.py`
> Question: on the PUBLIC SWE-bench Verified leaderboard, how many of the 500
limits: public leaderboard results only (134 submissions); single snapshot of SWE-bench/experiments; no re-runs.

### 3. finding: The top 30 SWE-bench Verified submissions (79.2% down to 70.4%) collapse into 3 tiers of 8/12/10 that an exact McNemar test at alpha 0.05 cannot separate within
file: `analysis/p5_factorial.py`
> print("F. INDISTINGUISHABILITY TIERS — top 30 of SWE-bench Verified")
file: `analysis/p5_factorial.py`
> print("  A submission joins the current tier if an exact McNemar test cannot")
> print("  separate it from that tier's leading submission at alpha=0.05.\n")
file: `analysis/fig2_redesign.py`
> Numbers: analysis/p0_output.txt (285/51/164), p6 tiers (8/12/10).
file: `release/tiers_verified_top30.csv`
> 1,1,20251205_sonar-foundation-agent_claude-opus-4-5,396,500,79.2
file: `release/tiers_verified_top30.csv`
> 3,29,20250515_Refact_Agent,352,500,70.4
limits: sequential tier construction without multiple-comparison correction; the authors argue Holm correction can only remove separations, so the tier count is an upper bound; linkage-rule robustness checked in p9.

### 4. finding: Retiring degenerate instances (keeping the 209 informative for the top 20) widens the top-30 score spread from 8.8 to 18.7 pp but separates 0 of 29 adjacent pairs, same as on all 500; only 3 adjacent pairs swap rank
file: `analysis/fig4_redesign.py`
> Numbers recomputed from data; must match p8 (8.8 -> 18.7 pp, 3 swaps, 0/29).
file: `analysis/fig4_redesign.py`
> top30, top20 = ranked[:30], ranked[:20]
> cnt20 = {t: sum(1 for _, s in top20 if t in s) for t in universe}
> info209 = {t for t in universe if 0 < cnt20[t] < 20}
> assert len(info209) == 209
file: `analysis/fig4_redesign.py`
> assert (sep500, sep209, len(swaps)) == (0, 0, 3)
limits: paired exact binomial (McNemar) tests at p < 0.05 on adjacent pairs only; SWE-bench Verified top 30 only.

### 5. technique: To size a benchmark that separates two systems, use the paired McNemar requirement d >= 1.96*sqrt(m) on discordant instances; scaling instances that look like the old ones needs k >= 1.96^2 * m / d^2 times more
file: `analysis/p11_what_would_it_take.py`
> For a paired (McNemar) comparison with m discordant instances and imbalance
> d = |b - c|, separation at alpha=.05 needs roughly d >= 1.96*sqrt(m). Scaling a
> benchmark by a factor k while preserving its discordance and imbalance rates
> sends m -> k*m and d -> k*d, so the requirement becomes
>
>         k*d >= 1.96*sqrt(k*m)   <=>   k >= (1.96^2) * m / d^2 .
>
> That is the multiplier needed if the new instances look like the old ones. The
> alternative is instances with a higher imbalance rate, which is what "breaking
> the nesting" means quantitatively.

### 6. instance: A coding-agent leaderboard score belongs to a (model, scaffold) pair, so reading it as a model ranking is a confound; the analysis decomposes it with within-cell replication noise and difference-in-differences on crossed subgrids (unmeasured)
file: `analysis/p5_factorial.py`
> The leaderboard reports one number per submission. That number is produced by a
> (model, scaffold) pair, but is read as a model ranking. This script measures how
> much of it each factor moves, using only public per-instance results and the
> public `metadata.yaml` model tags.
file: `analysis/p5_factorial.py`
> print("\n  A model's leaderboard position is determined by which scaffold its")
> print("  best submission happened to use, not by the model alone.")
