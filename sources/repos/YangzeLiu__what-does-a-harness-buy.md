---
repo: YangzeLiu__what-does-a-harness-buy
url: https://github.com/YangzeLiu/what-does-a-harness-buy
commit: ae47f036733b86de26c036b0008cf41851211c8d
studied: 2026-11-16
files_read: [README.md, reference_outputs/tables/tableA4_budget.tex, reference_outputs/tables/table2_pool447.tex, reference_outputs/tables/table1_hard45.tex, reference_outputs/tables/tableA7_thinking.tex, reference_outputs/tables/tableA6_opus.tex, reference_outputs/numbers_rep.tex, reference_outputs/numbers.tex, reference_outputs/numbers_ovf.tex, analysis/cutoff_audit.txt, analysis/b38_paired.txt, analysis/b38_trigger_stability.txt, analysis/tb_table.txt, analysis/main_table.py, analysis/agg.py, scripts/patch_oc_autocontinue.py]
---
Data and analysis code for the paper "What Does a Harness Buy? Tokens, Mostly.", which holds the model fixed and swaps the coding-agent harness (Claude Code, mini-SWE-agent, OpenCode) on SWE-bench Verified, with reruns to calibrate noise. Raw trajectories are not included; all numbers come from a shipped trial table and generated outputs.

## Items

### 1. finding: With the model fixed, swapping the harness flips as many task outcomes as rerunning the same harness (13% each on 45 hard tasks), while cost per task differs by up to 3x across harnesses.
file: `README.md`
> On the 45 hardest tasks, swapping the harness flips as many task outcomes as rerunning the same harness, 13% in both cases, while cost per task differs by up to 3x.
file: `README.md`
> On 447 tasks and the two models run there, Claude Code and mini-SWE-agent are equivalent within five points. On a 45-task hard subset and five models, swapping the harness flips as many tasks as rerunning the same harness, 13% in both cases.
limits: SWE-bench Verified only; hard45 subset of 45 tasks and five models, pool447 with two models (Qwen3.6-35B-A3B, Qwen3.8-27B); harness versions Claude Code 2.1.259 to 2.1.273, mini-SWE-agent 2.4.6, OpenCode 1.18.30/1.18.31; raw trajectories not yet released.

### 2. finding: Harness cost gap comes from resent context: system prompt plus tool schemas run from about 800 tokens (mini-SWE-agent) to about 16,600 (Claude Code) per call; the preamble is about a quarter of the per-step input gap between Claude Code and OpenCode, the longer history the rest.
file: `README.md`
> The system prompt and tool schemas are resent with every step, from about 800 tokens in mini-SWE-agent to about 16,600 in Claude Code.
file: `reference_outputs/tables/tableA4_budget.tex`
> Fixed cost per call$^{a}$ & 17{,}134 & 1{,}382 & 7{,}579 \\
file: `reference_outputs/tables/tableA4_budget.tex`
> \textbf{Measured input per step}$^{e}$ & \textbf{75{,}286} & \textbf{45{,}897} & \textbf{35{,}039} \\
file: `README.md`
> With GLM-5.3-Flash on the 45 hard tasks, the preamble accounts for about a quarter of the per-step input gap between Claude Code and OpenCode, and the longer history for the rest (Table A4).
limits: GLM-5.3-Flash on hard45, 45 runs per harness; harness system prompts are not in the logs so the preamble is a residual; that Claude Code resends reasoning blocks is inferred from a fit, not observed; Claude Code reconstruction is an upper bound because of auto-compaction (8 of 45 runs).

### 3. finding: Steps count twice in cost: everything a step appends is resent on every later call; Claude Code ran 88.1 steps per run vs 80.2 (mini) vs 55.1 (OpenCode), and auto-compacted in 8 of 45 runs vs 0 for the others.
file: `reference_outputs/tables/tableA4_budget.tex`
> Steps per run & 88.1 & 80.2 & 55.1 \\
> Runs with an auto-compaction (of 45)$^{d}$ & 8 & 0 & 0 \\
file: `README.md`
> The number of steps counts twice, since each step is another call and makes every later call longer.
limits: GLM-5.3-Flash on hard45, 45 runs per harness; compaction thresholds differ by harness (Claude Code compacts at a median of 168k prompt tokens, OpenCode at 78k).

### 4. finding: The one harness effect beyond noise is a loss: on 447 tasks OpenCode trails mini-SWE-agent by 9.2 points and Claude Code by 7.9 points with Qwen3.8-27B (McNemar p<.001), while CC and mini are equivalent.
file: `reference_outputs/tables/table2_pool447.tex`
> Qwen3.8-27B & CC$-$mini & 444 & 347 & 353 & 17 & 23 & $-$1.4 [$-$4.2, +1.5] & .43 & equivalent \\
>  & CC$-$OC & 444 & 347 & 312 & 52 & 17 & +7.9 [+4.3, +11.5] & $<$.001 & inferior $B$ \\
>  & mini$-$OC & 445 & 353 & 312 & 57 & 16 & +9.2 [+5.5, +12.9] & $<$.001 & inferior $B$ \\
file: `README.md`
> The one harness effect that clears the noise is a loss: OpenCode trails by up to 9 points on the large pool, and on one model half of that gap sits in runs its output cap cut short.
file: `README.md`
> On 447 tasks and the two models run there, Claude Code and mini-SWE-agent are equivalent within five points.
limits: two local Qwen models on pool447, one run per cell; on one model half the gap is attributed to output-cap cutoffs.

### 5. finding: An output-length cut kills OpenCode runs but not Claude Code's: OpenCode trials with a cut passed 7.9% (34 of 38 ended on the cut) vs 75.9% without; Claude Code injected 64 resumes and its cut trials still passed 69.2%.
file: `analysis/cutoff_audit.txt`
> == cc-qwen-pool447-nw
>    trials scanned          : 447
>    trials with >=1 cut     : 52  (11.6 %)
>    cut events              : 66
>    trials ending on the cut: 1
>    pass rate with a cut    : 69.2 % [55.7, 80.1] (36/52)
>    pass rate without       : 79.1 % [74.8, 82.9] (311/393)
>    claude-code breakdown   : 64 resume injections, 2 cap errors (1 of them on the compaction request)
file: `analysis/cutoff_audit.txt`
>    trials with >=1 cut     : 38  (8.5 %)
>    cut events              : 39
>    trials ending on the cut: 34
>    pass rate with a cut    : 7.9 % [2.7, 20.8] (3/38)
>    pass rate without       : 75.9 % [71.5, 79.8] (309/407)
limits: one model (Qwen on pool447), one run per harness; observational, cut trials are not a random sample.

### 6. technique: A cutoff-recovery transplant: after OpenCode's run, if the last step ended with finish_reason=length or the repo is unmodified, send up to N "--continue" turns with Claude Code's own post-max_tokens recovery prompt.
file: `scripts/patch_oc_autocontinue.py`
> HARBOR_OC_AUTOCONTINUE=N: after the stock `opencode run`, if the last step ended with finish_reason=length
> (32k runaway think cut off) OR the repository is unmodified, send up to N follow-up turns with
> `opencode run --continue "<MSG>"` (same session), appending JSON events to /logs/agent/opencode.txt and
file: `scripts/patch_oc_autocontinue.py`
> MSG = ("Output token limit hit. Resume directly — no apology, no recap of what you were doing. "
>        "Pick up mid-thought if that is where the cut happened. Break remaining work into smaller pieces.")

### 7. finding: The recovery transplant did not significantly help: on 41 tasks mean reward 0.5854 to 0.6341 (Wilcoxon p = 0.2891) at 1.301x input tokens; the cut that selected the tasks recurred in only 3/41 on rerun vs 33/41 originally.
file: `analysis/b38_paired.txt`
>    tasks n=41   mean per-task reward: stock 0.5854  ac 0.6341   delta +0.0488
>    Wilcoxon signed-rank: non-zero diffs 8, two-sided p = 0.2891  [exact]
file: `analysis/b38_paired.txt`
>    input tokens   1.301x  [1.111, 1.524]  n=41
file: `analysis/b38_trigger_stability.txt`
>    length cut: parent 33/41 (80%)   rerun 3/41 (7%)
limits: Qwen3.8 with OpenCode, 41 tasks, 82 trials per arm (2 attempts per task); tasks selected on a post-hoc trigger that rarely recurred, and the per-protocol contrast is marked "mechanism check, not a causal estimate"; A/A wall-clock floor 1.10-1.16x.

### 8. finding: Removing Claude Code's edit tools (Bash-only), removing the shell, or using a year-older Claude Code (1.0.100) moved Claude Opus 5 hard45 results within about twice rerun noise (34 to 37 of 45 vs 35-36 control; floor 6/135 = 4.4% flips); 1.0.100 cost 0.73 vs 1.83 USD/trial.
file: `reference_outputs/tables/tableA6_opus.tex`
> Control, run 1 & 2.1.263 & 36 & [66.2, 89.1] & --- & --- & 15{,}984 & 4{,}916 & 34 & 1.83 \\
> Control, run 2 & 2.1.263 & 35 & [63.7, 87.5] & --- & 1.00 & 12{,}777 & 5{,}927 & 32 & 1.51 \\
file: `reference_outputs/tables/tableA6_opus.tex`
> Bash-only, run 2 & 2.1.263 & 37 & [68.7, 90.7] & 7/135 & 1.00 & 12{,}250 & 5{,}853 & 28 & 1.63 \\
> No shell & 2.1.263 & 34 & [61.3, 85.8] & 4/135 & 0.50 & 16{,}734 & 10{,}031 & 26 & 1.86 \\
> Claude Code 1.0.100 & 1.0.100 & 34 & [61.3, 85.8] & 12/135 & 0.62 & 3{,}351 & 0 & 26 & 0.73 \\
file: `reference_outputs/tables/tableA6_opus.tex`
> the within-control floor --- the same count between the three control runs themselves --- is 6/135 $=$ 4.4\%, so no setting here separates itself from rerun noise by more than about a factor of two.
file: `reference_outputs/tables/tableA6_opus.tex`
> Claude Opus~5 through Claude Code on hard45, 45 tasks per row, no web access; every row is one run
limits: one run per row (Bash-only run twice), 45 tasks, no web access; USD is Claude Code's self-reported list-price cost on a subscription, "a token-weighted effort index, not spend"; 1.0.100 predates extended thinking on by default.

### 9. finding: Turning thinking off at the server hurt mini-SWE-agent by 11.1 points (p 0.04) but not Claude Code (+2.2) or OpenCode (+3.4) with Qwen3.6-35B-A3B on hard45.
file: `reference_outputs/tables/tableA7_thinking.tex`
> Claude Code & 21/90 & 22/87 & 0.233\,$\to$\,0.256 & +2.2 & 7\,/\,5 & 0.77 & 103.5\,$\to$\,126 & 27{,}761\,$\to$\,24{,}550 \\
> mini-SWE-agent & 28/90 & 18/90 & 0.311\,$\to$\,0.200 & $-$11.1 & 2\,/\,10 & 0.04 & 106.5\,$\to$\,98 & 25{,}198\,$\to$\,20{,}582 \\
> OpenCode & 15/88 & 16/86 & 0.148\,$\to$\,0.182 & +3.4 & 7\,/\,5 & 0.77 & 56\,$\to$\,78.5 & 14{,}018\,$\to$\,15{,}949.5 \\
file: `reference_outputs/tables/tableA7_thinking.tex`
> This is one $k{=}2$ observation on 45 tasks.
file: `reference_outputs/tables/tableA7_thinking.tex`
> Qwen3.6-35B-A3B on hard45, no web access, two independent runs per side and per harness (90 attempts)
limits: one k=2 observation on 45 tasks; 9 attempts lost to verifier faults; OpenCode arms here run without pre-placed ripgrep, unlike the main tables.

### 10. finding: Harness comparisons need large task sets: at the observed rerun discordance, 45 tasks catch a 13-point gap only half the time, while 447 tasks resolve 5 points.
file: `README.md`
> The rerun data also give the resolution a harness comparison needs: at the observed discordance, 45 tasks catch a 13-point gap only half the time, and 447 tasks resolve 5 points.
limits: derived from the paper's own rerun discordance on SWE-bench Verified; power computed for its models and harnesses.

### 11. finding: The no-difference result transferred to Terminal-Bench 2.1: with Qwen3.6-35B, Claude Code 39.6%, mini-SWE-agent 39.2%, OpenCode 38.5% on 53 offline tasks.
file: `analysis/tb_table.txt`
> model: Qwen3.6-35B  |  subset: tb21 / offline-53
file: `analysis/tb_table.txt`
> TABLE A1 — TERMINAL-BENCH 2.1 (offline-53): pass rate % (passes/usable tasks) [Wilson 95%], no-web, seed 1
file: `analysis/tb_table.txt`
> |    CC    |   control-nw  |    21   |    53    |   39.6  |    [27.6,53.1]     |
> |   mini   |   control-nw  |    20   |    51    |   39.2  |    [27.0,52.9]     |
> |  OC-rg   | control-nw-rg |    20   |    52    |   38.5  |    [26.5,52.0]     |
limits: one model, seed 1, one run; 53 tasks after removing 34 network-needing and 2 broken qemu tasks.

### 12. technique: Scoring rule separates infrastructure failure from agent failure: a trial with one of 14 infra exception types is void and leaves the denominator, step/time-limit endings count as failures, and retries prefer a usable trial, ties to the latest.
file: `README.md`
> A trial lost to one of 14 infrastructure exception types is void and leaves the denominator, and a trial that ends at a step or time limit is scored as a failure. Where a task was retried within a run, a usable trial beats a void one and ties go to the latest finished trial.
file: `analysis/agg.py`
>          "cc_api_error"}   # keep identical to analysis/main_table.py INFRA (14 types)

### 13. finding: After excluding one repo (8 tasks) from a frozen SWE-bench Verified sample, a clean redraw churned 72 of 150 instances, while incremental drop-and-fill churned 4 in main150 and 3 in pilot30.
file: `benchmarks/selection_protocol.md`
> (3) the order in which the RNG is consumed. A clean redraw (`--mode fresh`)
> churned 72 of 150 instances, which would mean pulling 72 new container images
> and discarding pilot rollouts already run, to fix an 8-instance problem. The
file: `benchmarks/selection_protocol.md`
> Actual churn: 4 instances in main150 and 3 in pilot30.
file: `benchmarks/selection_protocol.md`
> Known side effects, both within the sanity thresholds:
>
> 1. pilot30 repo coverage falls from 10 to 8 (psf/requests and pylint are
>    lost), still above the floor of 6.
limits: one exclusion event (psf/requests, verifier hung to a 3000 s timeout on network access); seed 20260901; the incremental lists keep exact quotas, but the pilot's problem-statement long tail thinned from 16.7% to 13.3%.
