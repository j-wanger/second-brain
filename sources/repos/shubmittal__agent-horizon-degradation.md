---
repo: shubmittal__agent-horizon-degradation
url: https://github.com/shubmittal/agent-horizon-degradation
commit: 7fd20f6953fcaeb69a9ef38c78a352d3963de1be
studied: 2026-11-16
files_read: [README.md, RESULTS.md, DESIGN.md, CODE_AND_DATA.txt, code/runner.py, code/tasks.py, paper/main.tex]
---
An empirical study (paper, pre-registration, harness and raw trajectories) of how LLM agent task success decays as the number of dependent steps grows, with a control that separates step count from context length.

## Items

### 1. finding: success follows P ≈ a·r^H (geometric best fit in 28/36 model×task cells); per-step reliability r rises with scale but tops out near 0.68–0.72, never 1
file: `RESULTS.md`
> - **Shape:** geometric best-fit in **28/36** model×family cells; threshold in 8/36.
>   P(success) ≈ a·r^H.
> - **Per-step reliability r (direct, natural):** by model — llama1b 0.16, qwen7b 0.60,
>   llama8b 0.64, llama70b 0.61, qwen72b 0.71, deepseek 0.72, gpt4omini 0.68,
>   gemini 0.69, haiku 0.68. Rises with scale (Pearson +0.36 vs log10 params over open
>   models); proprietary models cluster near 0.68–0.72; none reach 1.
file: `RESULTS.md`
> **Dataset:** 10,664 analyzed agent trajectories. Streaming families =
> 9 models × 3 families × 5 horizons × 3 regimes × 25 trials; agentic family =
> 9 models × `toolqa` × 4 horizons (H≤16) × 15 trials. Backend: OpenRouter, temp 0.2,
> seeds recorded. Est. cost ≈ $6.7 of hosted inference.
limits: synthetic oracle-verifiable tasks ("at the cost of ecological validity", paper/main.tex); 25 trials per streaming cell, 15 per toolqa cell; single temperature 0.2 with "residual non-determinism"; 9 models up to DeepSeek-V3, GPT-4o-mini, Gemini-2.5-Flash-Lite, Claude-3-Haiku; three small models excluded for protocol non-adherence. CODE_AND_DATA.txt still says "5,625 trajectories total", inconsistent with the 10,664 in README/RESULTS.

### 2. finding: in a real tool-use loop (toolqa), every model falls from about 1.0 at H=2 to near 0 by H=16 (GPT-4o-mini 1.0→0.07, Claude-Haiku 1.0→0.00, DeepSeek 1.0→0.27)
file: `RESULTS.md`
> - **Agentic collapse (`toolqa`):** every model ~1.0 at H=2 → near 0 by H=16, incl.
>   deployed: GPT-4o-mini 1.0→0.07, Claude-Haiku 1.0→0.00, DeepSeek 1.0→0.27,
>   Qwen-72B 1.0→0.13.
limits: 15 trials per cell, horizons {2,4,8,16} only; the RESULTS table itself shows exceptions to "~1.0 at H=2" (Llama-3.2-1B 0.00 and Gemini-2.5-FL 0.20 at H2); temperature 0.2.

### 3. finding: keeping only a short window of history steepens decay (logit slope per horizon doubling −0.69 compressed vs −0.44 natural, p=3×10⁻⁶); padding context to match changes little (−0.40, p=0.51)
file: `RESULTS.md`
> - **Disentangling (logit slope per horizon doubling):** natural −0.44, compressed
>   −0.69 (p=3×10⁻⁶ vs natural), padded −0.40 (p=0.51, ≈ natural). Bounding context
>   STEEPENS decay ⇒ not context length; naive truncation backfires.
> - **Regime success (pooled, H=2→32):** natural 0.75→0.58, compressed 0.64→0.30,
>   padded 0.45→0.23.
limits: streaming synthetic families only (ledger/refchain/cipher), 25 trials per cell, temp 0.2. The "compressed" regime in code is history truncation where the model must carry its own state (see item 4), not an environment-provided summary as DESIGN.md describes, so the result speaks to naive truncation, not to good summarization.

### 4. technique: the "compressed" context policy sends only the system prompt plus the last 2 messages; the model must re-emit its full running state as JSON each step, so errors in its own state carry forward
file: `code/runner.py`
> def _context(history: list[dict], compressed: bool) -> list[dict]:
>     """Messages actually sent to the model this turn.
>     natural  -> full history.
>     compressed -> system + last 2 non-system messages (carried state + new obs).
>     """
>     if not compressed:
>         return history
>     system = history[0]
>     tail = history[1:]
>     return [system] + tail[-2:]
file: `code/tasks.py`
>             f"On every step, reply with EXACTLY ONE JSON object and nothing else, of "
>             f'the form: {{"state": <STATE>}}. '
>             f"Keep your state accurate; earlier mistakes are not corrected for you.\n"
file: `DESIGN.md`
> - **Compressed** — environment returns a compact running-state summary each turn,
>   holding context ≈ constant while steps grow ⇒ isolates *step-count* effect.

### 5. finding: within a trajectory per-step accuracy falls from 0.58 (first third) to 0.44 (last third), and 21% of trajectories have at least one malformed turn, rising with horizon
file: `RESULTS.md`
> - **Accelerating hazard:** per-step accuracy 0.58 (first third) → 0.44 (last third);
>   hazard_accelerates = True.
file: `RESULTS.md`
> - **Format/tool-call drift:** 21% of trajectories (≥1 malformed turn), rising with H.
limits: synthetic streaming tasks, temp 0.2, models as in item 1; none further stated.

### 6. idea: measure per-step reliability r on your own tasks and plan the achievable horizon as log(target)/log r, budgeting below it; report benchmark success resolved against horizon, not as one aggregate
file: `paper/main.tex`
> \textbf{For practitioners:} estimate per-step reliability $\rstep$ on your own tasks and
> treat the achievable horizon as $\log(\text{target})/\log \rstep$; because the hazard
> accelerates, budget below the geometric estimate. Do not reach for naive context
> truncation as a reliability fix---in our data it worsens decay. \textbf{For benchmark
> designers:} report success \emph{resolved against horizon}, not a single aggregate, and
file: `RESULTS.md`
> - **Benchmark-gap projection (mean r=0.61):** GAIA(8) 0.42, WebArena(15) 0.36,
>   τ-bench(20) 0.33, SWE-bench/OSWorld(30) 0.30, TheAgentCompany(100) 0.24.

### 7. technique: tolerant action parsing pulls every balanced JSON object from a reply and takes the last one carrying the wanted key, because some models replay the exchange before the operative object; invalid replies get a fixed format reminder
file: `code/runner.py`
> def extract_json(text: str, want_key: str | None = None) -> dict | None:
>     """Pull a JSON object out of a model reply. If want_key is given, return the
>     LAST object that contains it (models that replay the whole exchange end with
>     the operative object); otherwise the first object. None if unparseable."""
file: `code/runner.py`
>                 "Invalid format. Reply with exactly one JSON object: a tool call or an answer."})
