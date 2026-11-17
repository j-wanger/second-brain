---
repo: TianyuCodings__S1-Arena
url: https://github.com/TianyuCodings/S1-Arena
commit: 28e16b16cdf68800a4cba148c3c6ea036f75bda3
studied: 2026-11-16
files_read: [README.md, leaderboard/README.md, leaderboard/results.json, docs/models.md, docs/tasks_route.md, docs/tasks_step.md, s1arena/render.py, s1arena/models/gateway_llm.py, s1arena/models/local_lm.py, s1arena/models/thinking_lm.py, scripts/run_think_budgets.py, scripts/bootstrap_compare.py, s1arena/tasks/route/pruning.py, s1arena/tasks/route/memory.py]
---
A benchmark of discrete decisions (classification, routing, tool choice, memory write, context pruning, agent step judgments, closed-loop control) that scores fast "System-1" decision models and generative LLMs on the same probability-distribution outputs, with accuracy, Brier, latency and cost.

## Items

### 1. idea: Many agent sub-decisions (next tool, did the agent finish, is this phishing) are discrete choices; pose them as typed questions answered with probability distributions so cheap fast models and LLMs can be compared on accuracy and calibration.
file: `README.md`
> Many applications ask a language model for a discrete decision: is this e-mail phishing, which tool comes next, did
> the agent finish the task. S1-Arena measures how well models make such decisions and how good their probabilities
> are. Every request holds an input and one or more typed questions, and every model answers each question with a
> probability distribution over its options.

### 2. finding: On the non-agentic tasks, Claude Opus 5.5 leads at 81.1% accuracy (Brier 0.232, 2,293 ms, $10.38 per thousand requests); Gemma-4-31B reaches 73.9% at 60 ms and Jev 1.13 72.6% at $0.05.
file: `README.md`
> | 1 | Claude Opus 5.5 | closed LLM | 81.1% | 0.232 | 2,293 ms | $10.38 |
> | 2 | GPT-6 Astra | closed LLM | 80.1% | 0.282 | 2,189 ms | $15.05 |
> | 6 | Gemma-4-31B | open LLM | 73.9% | 0.474 | 60 ms | 142 GPU-s |
> | 7 | Decision-2.0-Vega-27B | System-1 | 73.0% | 0.343 | 228 ms | 316 GPU-s |
> | 8 | Jev 1.13 | System-1 | 72.6% | 0.349 | 321 ms | $0.05 |
file: `docs/models.md`
> Closed LLMs answer without
> reasoning where they can. Claude Opus 5.5, GPT-6 Astra, Grok 4.7 and gpt-oss cannot turn reasoning off; they run at
> their lowest effort.
limits: closed LLMs give verbalized probabilities while open LLMs are read from label-token log-probabilities, so probability sources differ by family; reasoning could not be turned off for some closed models (lowest effort used); a question without an answer scores 0; open-model cost is in H100-equivalent GPU-seconds, not USD; render.py marks the LLM configuration as provisional.

### 3. technique: Every chat LLM gets one shared, untuned prompt asking for per-option probabilities in JSON; the parser takes the last JSON object naming a question, and an unparsable reply or missing question scores 0 (uniform for Brier).
file: `s1arena/render.py`
> """One prompt template for every LLM, so no model gets a hand-tuned prompt.
file: `s1arena/render.py`
> Replies may wrap the JSON in code fences, add prose (with braces, e.g. LaTeX) around it,
>     or revise an earlier answer; the last top-level JSON object naming a question wins.
file: `docs/models.md`
> - **No answer scores 0.** A failed call, a reply that cannot be used, a question the reply leaves out, or an input
>   the model refuses (for example because it is longer than its context) counts as wrong. For the Brier score and
>   calibration, such a question counts as a uniform distribution.

### 4. technique: Local models answer in one forward pass: the prompt ends at the answer slot, label-token log-probabilities (A, B, ...; zero-padded numbers past 26 options; yes/no with capitalized variants summed) are softmaxed into the distribution.
file: `s1arena/models/local_lm.py`
> A request is answered question by question. The prompt shows the state, one question and its options under short
> labels (A, B, ... for choices; 0-9 for score levels; yes / no for booleans) and ends where the answer starts. One
> forward pass then gives the log-probability of every label token at that position (vLLM's logprob_token_ids), and a
> softmax over the labels is the answer distribution.
file: `s1arena/models/local_lm.py`
> Questions with more than 26 options get
> zero-padded numbers as labels ("001" ... "151"), which all have the same length.

### 5. technique: Thinking-budget sweeps reuse one thought per question: sample up to the largest budget, then cut the thought at each smaller budget B, close it and read the answer, since an autoregressive model's first B tokens do not depend on the cap.
file: `s1arena/models/thinking_lm.py`
> - decide_budgets answers requests at several budgets from one thought per question, written up to the largest budget;
>   the thought at budget B is its first B tokens.
>   - An autoregressive model's first B tokens do not depend on how many may follow, nor do DiffusionGemma's first
>     blocks. So each budget is distributed as its own run, and the budgets differ only in where the thought is cut.
file: `scripts/run_think_budgets.py`
>     engine = models[budgets[-1]]  # its thoughts, up to the largest budget, serve every budget

### 6. finding: For DiffusionGemma after a thought, reading a fixed answer slot left a median label mass of 0.002 on 93 pilot questions; reading the first token after the closed thought gave median mass 1.000, and without a thought the two reads agree (0.806 vs 0.817 accuracy).
file: `s1arena/models/thinking_lm.py`
> - **The slot read does not work after a thought either.** Pinning the close tag first on the canvas, as the think=0
>   layout of dgemma: does, leaves a median label mass of 0.002 on 93 pilot questions, with the close tag itself on top.
file: `s1arena/models/thinking_lm.py`
>   - The labels then get a median mass of 1.000; without a thought, this read and the slot read agree (accuracy 0.806
>     and 0.817 on the same questions).
limits: 93 pilot questions for the slot-read result; one model (DiffusionGemma); no trial count stated.

### 7. technique: Context-pruning gold labels are computed by leave-one-out ablation: remove each paragraph in turn and re-solve a generated multi-hop question over fictional entities; a paragraph is needed only if its removal breaks the answer.
file: `s1arena/tasks/route/pruning.py`
> - generated fact chains: a paragraph is needed when, with it removed and every other paragraph
>   kept, the question can no longer be answered (leave-one-out ablation, computed by a solver);
file: `docs/tasks_route.md`
> Fictional people, companies, cities and countries, so world knowledge cannot fill a gap.

### 8. technique: Model comparison uses a paired bootstrap over items stratified by task (same resampled items for every model) for 95% intervals and rank intervals, plus a rescoring on the common subset every model answered to show how much failure-as-wrong moves a model.
file: `scripts/bootstrap_compare.py`
> - a paired bootstrap over items, stratified by task (the same resampled items for every model): 95% intervals of
>   accuracy and Brier per model, the interval of each model's overall rank, and for every pair of models the share of
>   replicates in which the first one is better;
> - the common subset: the items that every model answered without a failure, rescored (a task left without items is
>   dropped), optionally ignoring the failures of some models (--common-ignore); and each model on its own answered
>   items. Both show how much scoring failed answers as wrong moves a model.

### 9. instance: Memory write and retrieval are benchmarked as separate binary decisions (store this turn? draw on stored memories for this reply?), with crowdworker behaviour as gold. (unmeasured)
file: `s1arena/tasks/route/memory.py`
> Write: should the latest dialogue turn be stored in long-term memory? Gold is whether
> Multi-Session Chat crowdworkers wrote a memory summary for that turn.
> Retrieve: should the next reply draw on stored memories about the user? Gold is whether the
> DuLeMon crowdworker playing the bot used one of the user memories in that reply.
