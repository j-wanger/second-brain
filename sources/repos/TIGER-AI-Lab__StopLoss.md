---
repo: TIGER-AI-Lab__StopLoss
url: https://github.com/TIGER-AI-Lab/StopLoss
commit: c131d69d410d9f89d840981bc09bb1e6e9216cc8
studied: 2026-11-16
files_read: [README.md, homepage/index.html, stoploss/windows.py, stoploss/policy.py, stoploss/sequence.py, stoploss/score.py, stoploss/costs.py, stoploss/bootstrap.py, stoploss/judges/prompt.py, stoploss/judges/runner.py, stoploss/collect/gateway.py, configs/evaluation_example.json]
---
Code, configs and paper results for StopLoss, a small fine-tuned (7-8B, LoRA) external monitor that reads recent windows of a coding agent's trajectory, predicts whether the run will fail verification, and stops it early; compared against frontier LLM judges on cost per retained solve.

## Items

### 1. technique: Train a failure monitor with no step annotation: every window of a failed run is labelled ABORT; on successful runs the last two tool steps are DELIVER and earlier ones CONTINUE.
file: `stoploss/windows.py`
> Labels come from the final outcome only: every window of a failed run is ABORT; on a successful run the windows at
> the last two tool steps (k >= n - 1) are DELIVER and earlier ones CONTINUE. Runtime stopping uses only the ABORT score.
file: `stoploss/windows.py`
> def label_for(k: int, n_steps: int, reward: float) -> str:
>     if reward == 1.0:
>         return "DELIVER" if k >= n_steps - 1 else "CONTINUE"
>     return "ABORT"

### 2. technique: Monitor input is a bounded window: step count plus the 3 most recent action/observation pairs (actions cut to 700 chars, observations 900); over a 1,600-token budget the middle is dropped, keeping a quarter from the start.
file: `stoploss/windows.py`
> If the templated window exceeds the token budget (1,600 tokens in the paper), the middle of the window body is
> removed: the step-count header and the question are kept, and the body keeps a quarter of its token budget from the
> beginning and the rest from the end, marked with ``[... middle omitted ...]``.
file: `stoploss/windows.py`
> ACTION_CHARS, OBSERVATION_CHARS = 700, 900
> RECENT_STEPS = 3

### 3. technique: Failure score from one forward pass with no generation: softmax over the next-token logits of the first tokens of the three answer words, read at ABORT.
file: `stoploss/score.py`
> s(k) = softmax over the next-token logits of the first tokens of CONTINUE, DELIVER and ABORT, read at ABORT.
file: `stoploss/sequence.py`
> def first_token_ids(tok) -> list[int]:
>     """First token of CONTINUE, DELIVER and ABORT: the three logits of the failure-score readout."""
>     return [label_ids(tok, y)[0] for y in LABELS]

### 4. technique: Stop threshold calibrated only on successful runs to cap false kills at a nominal rate; checks start at tool step 5 and repeat every 3 steps; a stopped successful run counts as a lost solve in cost per retained solve.
file: `stoploss/policy.py`
> Calibration: for each successful calibration run that reaches a checkpoint take its maximum checkpoint score;
> with n such runs and a nominal false-kill rate rho, tau is placed just above the (floor(rho * n) + 1)-th largest
> maximum, so at most floor(rho * n) calibration successes would be stopped (tied maxima are never split).
file: `stoploss/policy.py`
> FIRST_CHECK, CHECK_EVERY = 5, 3
> RATES = (0.02, 0.05, 0.10)

### 5. finding: A 7-8B outcome-trained monitor costs about $0.00024 per check; on Verified with GPT-5.6 Luna it keeps 99% of successful runs and cuts cost per retained solve 4.5%; on the Pro subset savings reach 31% (48% with Qwen3-8B), below every LLM judge in all four settings.
file: `README.md`
> - **Cheap checks.** A check costs an estimated $0.00024 (primary ensemble), one to two orders of magnitude less than
>   with any judge we tested.
> - **Net savings.** On Verified with GPT-5.6 Luna, StopLoss keeps 99% of successful runs and lowers the cost per
>   retained solve by 4.5%. On the costlier Pro subset the savings reach 31%, and 48% with a Qwen3-8B backbone.
> - **Cheaper than every judge.** In all four settings, all three backbones have a lower cost per retained solve than
>   every judge policy.
file: `README.md`
> stopping values within a setting. **StopLoss** is the primary Qwen2.5-7B-Instruct ensemble (5 seeds); the indented rows
> are the Qwen3-8B and Qwen2.5-Coder-7B-Instruct ensembles (4 seeds each). GPT-5.6 judges read GPT-5.6 Luna runs and
> Claude judges read Claude Sonnet 4.6 runs; tier AUC uses every run with a verdict.
limits: ensembles of 5, 4 and 4 seeds; trained on SWE-rebench runs of GPT-5.6 Luna and Terra; evaluated on SWE-bench Verified (425 runs per executor) and a SWE-bench Pro subset (213 runs); the per-check cost is "estimated"; on Verified with Claude Sonnet 4.6 the primary ensemble's ΔCPS is +0.2 with 0.0% failure capture (README Table 1).

### 6. finding: The best failure ranker is not the cheapest stopper: Claude Opus 5 had the highest tier AUC (0.747) but its checks cost 44.9% of the execution budget while avoiding only 16.0%, raising cost per solve by a third (+34.7%).
file: `homepage/index.html`
>           <div class="big">+34.7% <small>for the best ranker</small></div>
>           <p>On Verified/Sonnet, Claude Opus 5 has the highest tier AUC in the study (0.747), but its checks cost 44.9% of the execution budget while it avoids only 16.0%, so cost per solve rises by a third.</p>
limits: one setting (SWE-bench Verified, Claude Sonnet 4.6 executor, 425 runs); judges read only Claude-executor runs (same-family protocol).

### 7. idea: Early stopping lowers cost per solve only when the share of execution cost avoided exceeds monitoring cost (as a share of full execution) plus the share of successful runs stopped; so the monitor must be cheap, not just accurate.
file: `homepage/index.html`
>           <p>Stopping lowers cost per solve only when the share of execution cost it avoids (<i>g</i>) exceeds monitoring cost as a share of full execution cost (<i>m</i>) plus the share of successful runs it stops (<i>r</i>). A small monitor keeps <i>m</i> small.</p>

### 8. finding: A frozen stop threshold does not transfer across benchmarks: with similar tier AUC on Verified (0.622) and Pro (0.614), it stopped 1.0% vs 27.8% of successful runs.
file: `homepage/index.html`
>           <div class="big">1.0% vs 27.8% <small>false kills</small></div>
>           <p>On Luna runs, the primary StopLoss ensemble has a similar tier AUC on Verified (0.622) and Pro (0.614), yet its frozen threshold stops 1.0% and 27.8% of successful runs. One plausible contributor: successful Pro runs are longer (median 16 vs 13 tool steps), so they face more checks.</p>
limits: GPT-5.6 Luna executor only; the cause (longer successful Pro runs, median 16 vs 13 steps) is offered as "one plausible contributor", not tested.

### 9. finding: Outcome training lifts first-check failure prediction from chance: at tool step 5 the trained ensemble's AUC is 0.642 (Verified/Luna) and 0.645 (Pro/Luna) versus 0.494 and 0.450 for the untuned base.
file: `homepage/index.html`
>           <div class="big">0.642 AUC <small>at tool step 5</small></div>
>           <p>The primary Qwen2.5-7B-Instruct ensemble already separates failures from successes at the first check: an ordinary AUC (one observation per run reaching step 5) of 0.642 on Verified/Luna and 0.645 on Pro/Luna, against 0.494 and 0.450 for its untuned base.</p>
limits: primary Qwen2.5-7B-Instruct ensemble (5 seeds), Luna executor only; the gain combines training and seed ensembling per the homepage note.

### 10. technique: LLM-judge scoring never accepts a truncated answer, caps each window at six requests, stops after a streak of invalid scores, and bills from the per-request call ledger (failed and truncated calls included), not from score rows.
file: `stoploss/judges/runner.py`
> Retry ladder of one window (``score_window``), at most six requests in total:
>   * normal termination (finish = stop) with a parsed answer -> score p = answer / 100;
>   * truncated answer (finish = length) -> never accepted, even with a number in it: Claude judges climb the
>     max_tokens ladder 4000 -> 8000 -> 16000; GPT judges (no output cap) are retried up to ``length_retries`` times;
file: `stoploss/judges/runner.py`
>   * ``max_failed_streak`` windows in a row without a valid score -> the run stops instead of burning requests.
file: `stoploss/judges/runner.py`
> The bill comes from calls.jsonl (every request is paid, failed and truncated ones included), never from the score rows.

### 11. technique: A metering gateway between agent and provider writes one ledger line per call and enforces a per-run spend valve: once booked spend reaches it, further calls get HTTP 402.
file: `stoploss/collect/gateway.py`
>   * writes one ledger line per call with provider-neutral token counts (see ``stoploss.collect.ledger``);
>   * enforces the executor's per-run spend valve: once a run's booked spend reaches the valve, further calls get
>     HTTP 402. The call that crosses the valve is allowed and recorded, so a small overshoot is possible.

### 12. technique: Paired repository-cluster bootstrap: tasks are clustered by repository and one resample matrix is shared across all methods and executors so method differences are paired.
file: `stoploss/bootstrap.py`
> Tasks are clustered by repository. For each benchmark one matrix of cluster multiplicities is drawn and shared by
> every method and by both executors of that benchmark, so differences between methods (and cells) are paired
> resample by resample. A drawn repository carries all of its runs and windows.
