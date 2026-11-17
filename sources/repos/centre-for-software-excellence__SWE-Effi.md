---
repo: centre-for-software-excellence__SWE-Effi
url: https://github.com/centre-for-software-excellence/SWE-Effi
commit: c81bdc29482664f01380447ddf2a7658caf71c91
studied: 2026-11-16
files_read: [README.md, website/src/docs/about/introducing-SWE-effi.mdx, website/src/docs/about/submit-your-entry.mdx, scripts/transform-benchmark.py, benchmark/results/agent-scaffold-stats/]
---
A leaderboard and blog post that re-evaluate SWE-bench agent scaffolds (AutoCodeRover, SWE-agent, OpenHands, Agentless, Agentless-Mini) paired with three LLMs on resolve rate under token, cost, CPU-time and inference-time budgets. The repo holds result JSON and the website; the evaluation script is not released.

## Items

### 1. idea: Judge an agent by how many tasks it solves within a resource budget, not by resolve rate alone: area under cumulative-solved-vs-budget curves for tokens, dollars, CPU time and inference time, each capped and normalised.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> To create a standardized "score" for each dimension of effectiveness, we first calculate the Area Under the Curve (AUC) for each metric. The X-axis of each curve (e.g., tokens, cost, time) is capped at a pre-defined upper bound to ensure a consistent calculation area for all AI systems.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
>   - Curve: Cumulative Solved Cases vs. Total Tokens per issue (up to a 2 million token budget cap).

### 2. finding: Failed runs cost far more than successes: SWE-Agent with GPT-4o-mini used 8.8 million tokens and 658 s on failures vs 1.8 million and 167.2 s on successes; OpenHands with Llama took 238.9 s failing vs 79 s succeeding.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> Take SWE-Agent with GPT-4o-mini as an example: a failed attempt consumes over 8.8 million tokens and 658 seconds, while a successful one requires just 1.8 million tokens and 167.2 seconds. That’s more than a 4x increase in both inference time and token cost when the agent is off track. The same pattern holds elsewhere—OpenHands with LLaMA-3.3-70B takes 238.9 seconds on average when it fails, compared to 79 seconds when it succeeds.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> We evaluated all scaffold-model combinations (each combination is a single AI system) on a focused subset of 50 issues randomly drawn from the well-respected SWE-bench-Verified dataset.
limits: 50 SWE-bench Verified issues (stratified sample), 5 scaffolds x 3 LLMs at default iteration limits with parallelism disabled; the authors say the results are "not intended to be a final, definitive verdict"; number of trials per issue not stated.

### 3. idea: Agents need futility detection: progress-aware scaffolds should detect stagnation and abort or redirect unproductive trajectories instead of looping until an external budget stops them.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> This “fail expensively” behavior highlights a critical capability gap: the lack of futility detection.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> Future research may explore how scaffolds can become **progress-aware**, identifying signals of stagnation—analogous to **code smells in software engineering**—and learning to **abort or redirect unproductive trajectories** before problem-solving spirals out of control.

### 4. finding: Token snowball: with naive append-everything memory, per-call input tokens grow steadily with call count even without progress; SWE-Agent with GPT-4o-mini often entered long high-token trajectories without converging.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> As the number of calls increases, input token consumption of each API call grows steadily in both cases—but crucially, this growth is roughly linear per call. This is because most agent frameworks today adopt a naïve memory accumulation strategy, where each new LLM response is appended to the next input prompt.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> Figure 5 shows that the Token Snowball Effect is particularly evident in SWE-Agent with GPT-4o-mini, which frequently enters long, high-token trajectories without converging on a fix.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
>   of LLM calls. One SWE-Bench task instance is selected from each of
>   AutoCodeRover, OpenHands, and SWE-agent as a showcase.
limits: the per-call growth plot shows one task instance per scaffold for three scaffolds; the claimed loss of reasoning quality from stale context is asserted, not measured.

### 5. finding: Scaffold results depend on the model: SWE-Agent resolved 28% with Qwen3-32B (35.5 calls, 440K input tokens) but 10% with GPT-4o-mini (181 calls, 8.1M tokens); simpler AutoCodeRover reached 38% with Qwen3-32B on 14.7 calls and 55.5K tokens.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> For example, SWE-Agent paired with Qwen3-32B achieves a 28% resolution rate with 35.5 API calls and 440K input tokens, but this drops to just 10% when using GPT-4o-mini, despite requiring 181 calls and over 8.1M input tokens—more than 18× the token cost.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> With Qwen3-32B, it achieves a 38% resolution rate using only 14.7 API calls and 55.5K input tokens—far more efficient than its peers.
limits: 50 SWE-bench Verified issues, default scaffold configurations, scaffolds modified where needed for API behaviour (e.g. Qwen3-32b streaming-only output); trials per issue not stated.

### 6. finding: Number of calls, not per-call intensity, drives total cost: with AutoCodeRover the reasoning model Qwen needed 15 calls vs 38 for Llama and used fewer total tokens.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> While a reasoning model may be more intensive per call, it enables the AI system to solve problems with fewer API calls (e.g., 15 calls for Qwen vs. 38 for Llama with AutoCodeRover). This reveals a critical insight: the primary driver of an AI system's total cost is the number of interactions, not the intensity of each one.
limits: same 50-issue subset and three models; Llama-3.3-70b was served FP8-quantized via Together.AI.

### 7. finding: Agentless had the highest resolve rate (48% with Qwen3-32B) but at 83.1 calls, 209.1 s inference and 727.9 s CPU time per issue, from generating multiple patches and running regression tests.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> Another key pattern is the performance of Agentless, which leads all scaffolds in resolution rate (48% with Qwen3-32B) but at the cost of significant computation: it consumes an average of 83.1 API calls, 209.1s inference time, and 727.9s CPU time—among the highest in the table.
limits: 50 SWE-bench Verified issues; scaffold default generation limits; parallelism disabled to measure sequential time.

### 8. finding: Provider-independent latency: a linear regression on 515,041 GPT-4o-mini call logs (9:1 split) predicts call time as 1.457 s overhead plus 4.266e-5 s per input token and 4.999e-3 s per output token, R² 0.79 on validation.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> we trained a predictive linear regression model based on 515,041 individual API call logs from our experiments running five scaffolds with GPT-4o-mini.
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> we partitioned our full log of API requests into a 9:1 training and validation set. We then trained a linear regression model on the training data to estimate normalized inference time. The resulting model achieved a strong R² score of 0.79 on the validation set
file: `website/src/docs/about/introducing-SWE-effi.mdx`
> - $1.457$s (Fixed Overhead $\alpha$): The constant base latency for any API call, representing fixed costs like network round-trips and initial request processing.
> - $4.266e^-5$ (Per-Input-Token Latency $\beta_1$): The time cost to process each input token, corresponding to the model's "prefill" phase.
> - $4.999e^-3$ (Per-Output-Token Latency $\beta_2$): The time cost to generate each output token, corresponding to the "decoding" phase.
limits: fitted on GPT-4o-mini via the OpenAI API only, then applied to all models and providers; the regression code is not in the repo.
