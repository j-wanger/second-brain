---
repo: gepa-ai__gepa
url: https://github.com/gepa-ai/gepa
commit: 8c7b697a71977980afc7537dac0881e784eef99f
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, docs/docs/blog/posts/2026-02-18-automatically-learning-skills-for-coding-agents/index.md, docs/docs/blog/posts/2026-10-06-named-failure-modes/index.md, docs/docs/blog/posts/2026-09-29-optimize-cheap-deploy-strong/index.md, docs/docs/blog/posts/2026-07-30-parallel-proposals/index.md, docs/docs/blog/posts/2026-04-09-gepa-at-scale-with-combee/index.md, docs/docs/blog/posts/2026-09-17-bridging-the-subjectivity-gap/index.md, docs/docs/blog/posts/2026-03-17-confidence-adapter-benchmark/index.md, docs/docs/blog/posts/2026-05-11-learning-fast-and-slow/index.md, src/gepa/strategies/instruction_proposal.py, src/gepa/strategies/acceptance.py, src/gepa/strategies/candidate_selector.py, src/gepa/proposer/reflective_mutation/reflective_mutation.py, src/gepa/proposer/reflective_mutation/combee.py, src/gepa/proposer/merge.py, src/gepa/gepa_utils.py, .claude/skills/gepa-optimize-anything/references/gotchas.md]
---
GEPA is an optimizer for any text parameter of an LLM system (prompts, skills, code, agent scaffolds): an LLM reads execution traces and evaluator feedback, proposes an edited candidate, and a Pareto-aware evolutionary search keeps the survivors. Its blog posts report several controlled measurements on how to run that loop.

## Items

### 1. technique: Reflective mutation: a reflection LLM gets the current instruction plus per-example inputs, outputs and evaluator feedback, and is told to fold niche domain facts and generalizable strategies into a rewritten instruction
file: `src/gepa/strategies/instruction_proposal.py`
> The following are examples of different task inputs provided to the assistant along with the assistant's response for each of them, and some feedback on how the assistant's response could be better:
file: `src/gepa/strategies/instruction_proposal.py`
> Read all the assistant responses and the corresponding feedback. Identify all niche and domain specific factual information about the task and include it in the instruction, as a lot of it may not be available to the assistant in the future. The assistant may have utilized a generalizable strategy to solve the task, if so, include that in the instruction as well.
file: `README.md`
> The key concept is **Actionable Side Information (ASI)**: diagnostic feedback returned by evaluators that serves as the text-optimization analogue of a gradient.

### 2. technique: Parent selection samples from a per-example Pareto front (best candidate on each validation example), drops candidates whose fronts are all covered by others, and weights each survivor by how many examples it leads
file: `src/gepa/gepa_utils.py`
> # A program is removable while every front it covers has another survivor.
file: `src/gepa/gepa_utils.py`
> sampling_list = [
>         prog_idx for prog_idx, freq in program_frequency_in_validation_pareto_front.items() for _ in range(freq)
>     ]
file: `README.md`
> 1. **Select** a candidate from the Pareto frontier (candidates excelling on different task subsets)

### 3. technique: Two-stage acceptance: a proposal is scored on the parent's minibatch and must strictly beat the parent's sum there before it earns a full validation-set evaluation; parents already perfect on the minibatch are skipped
file: `src/gepa/strategies/acceptance.py`
> Accept only if the sum of new subsample scores is strictly greater than the old sum.
file: `docs/docs/blog/posts/2026-07-30-parallel-proposals/index.md`
> In each iteration, GEPA samples a parent, proposes a mutation, evaluates it on a mini-batch, and, if it improves on its parent, evaluates it on the full validation set.
file: `src/gepa/proposer/reflective_mutation/reflective_mutation.py`
> self.logger.log(f"Iteration {i}: All subsample scores perfect for parent {task.parent_idx}. Skipping.")

### 4. technique: Reflection output that is known to be truncated (finish_reason length/max_tokens, or an unclosed think block) is rejected as a failed proposal instead of salvaged as a new instruction
file: `src/gepa/strategies/instruction_proposal.py`
> if cls._finish_reason(lm_out) in {"length", "max_tokens"}:
>             return True
file: `src/gepa/strategies/instruction_proposal.py`
> return SignatureParseResult.failure(f"reflection output is incomplete ({detail})")

### 5. finding: Skills learned automatically by GEPA on SWE-smith tasks raised Mini-SWE-Agent (gpt-5-mini) from 55% to 82% on Jinja and 24% to 93% on Bleve, and transferred to Claude Code: Haiku 4.5 on Bleve 79.3% to 98.3% while duration fell 173s to 142s
file: `docs/docs/blog/posts/2026-02-18-automatically-learning-skills-for-coding-agents/index.md`
> Under 300 rollouts, the Mini-SWE-Agent with GEPA-evolved skills achieves a resolve rate of 82% on Jinja and 93% on Bleve, compared to the baseline of 55% and 24% respectively.
file: `docs/docs/blog/posts/2026-02-18-automatically-learning-skills-for-coding-agents/index.md`
> On Bleve with Claude Haiku 4.5, average duration dropped from 173s to 142s while pass rate jumped from 79.3% to 98.3%.
file: `docs/docs/blog/posts/2026-02-18-automatically-learning-skills-for-coding-agents/index.md`
> - Generate ~300 SWE-smith tasks per repository
> - Create train (~200), validation (~50), and test (~60) splits from the tasks
file: `docs/docs/blog/posts/2026-02-18-automatically-learning-skills-for-coding-agents/index.md`
> on Bleve, Claude Haiku 4.5 jumps from 79.3% to 100% pass rate while running faster
limits: two repositories, ~60 test tasks each, number of trials not stated; the post's own summary says Haiku reached 100% on Bleve while its figure and conclusion say 98.3%; Sonnet 4.5 was saturated (Jinja 100.0% without skills vs 98.5% with); authors note some learned skills are specific to SWE-smith style issue-fixing tasks, which they call simpler than real-world tasks.

### 6. finding: Feeding reflection a judge's labels from an auto-learned failure taxonomy (AdaMAST) raised GEPA's held-out scores by 2.3, 8.6 and 9.7 pp on HotpotQA, IFBench and HoVer at the same $60 budget, with disjoint seed ranges
file: `docs/docs/blog/posts/2026-10-06-named-failure-modes/index.md`
> | HotpotQA (mean F1) | 0.4929 | 0.6559 (0.6511–0.6588) | **0.6788** (0.6758–0.6829) | +2.3 pp |
> | IFBench (prompt-level loose) | 0.3500 | 0.4622 (0.4517–0.4733) | **0.5478** (0.5300–0.5800) | +8.6 pp |
> | HoVer (strict all-document) | 0.4767 | 0.5593 (0.5433–0.5800) | **0.6567** (0.6367–0.6733) | +9.7 pp |
file: `docs/docs/blog/posts/2026-10-06-named-failure-modes/index.md`
> Adding these diagnoses alongside the standard evaluator feedback improves GEPA's held-out scores on HotpotQA, IFBench, and HoVer by up to 9.7 percentage points over standard GEPA, under the same \$60 online optimization budget (Figure 1).
file: `docs/docs/blog/posts/2026-10-06-named-failure-modes/index.md`
> The judge sees the task and the trajectory, but never the score, the gold answer, or the evaluator's feedback, so it diagnoses the process without being told whether the task succeeded.
file: `docs/docs/blog/posts/2026-10-06-named-failure-modes/index.md`
> - **Models.** Haiku 4.5 as the task model; Sonnet 4.6 for both GEPA's reflection model and the judge.
limits: three seeds per arm, paired; 150 train / 300 validation / 300 test; baseline feedback deliberately strong; taxonomy costs $4 to $6 one-time outside the budget; the authors state the taxonomy agreement values "do not establish the judge's reliability on held-out data"; the trimming step in the released pipeline was added after the study.

### 7. finding: Running the per-rollout task LLM on the cheapest model and only reflection on a strong model, then deploying the prompt on a stronger model, gave 59.4% vs 50.4% on HotpotQA at about 14x less cost ($7 vs $102); pooled gain +2.8% over 48 setups
file: `docs/docs/blog/posts/2026-09-29-optimize-cheap-deploy-strong/index.md`
> On HotpotQA,
> a prompt optimized this way deploys at **59.4%** against **50.4%** without using
> our recipe. That is a **+9.0 point** gain while
> spending about **14x less** ($7 vs $102). On IFBench the same recipe wins by
> **+7.5 points** at about **7x less**.
file: `docs/docs/blog/posts/2026-09-29-optimize-cheap-deploy-strong/index.md`
> Pooled across all setups the gain
> is **+2.8%** (95% CI [+1.3, +4.4]), positive in 36 of 48 setups. At n=3 per
> family the bars overlap, so read the ordering as a trend, not a ranking.
file: `docs/docs/blog/posts/2026-09-29-optimize-cheap-deploy-strong/index.md`
> The cheap task LLM does not need to solve the task. It only needs to rank
> candidates well enough that the strong reflector's good edits survive to the next
> generation.
limits: the post shows "a representative slice" of a sweep over four tasks and eleven models; n=3 per family, ordering is a trend not a ranking; on Claude/HotpotQA the recipe only tied; on prompt-insensitive tasks like LiveBench-Math it only matches.

### 8. finding: Proposing P×N candidates per step and evaluating them concurrently cut wall-clock time about 3 to 4x at 16-way parallelism and raised held-out scores (LiveBench-Math 68.9% to 72.1%, HoVer 49.0% to 60.0%) at equal metric-call budget, with a smaller validation-to-test gap
file: `docs/docs/blog/posts/2026-07-30-parallel-proposals/index.md`
> In our experiments, batching cut the wall-clock time by roughly 3 to 4×, while raising held-out test scores from 68.9% to 72.1% on LiveBench-Math and from 49.0% to 60.0% on HoVer.
file: `docs/docs/blog/posts/2026-07-30-parallel-proposals/index.md`
> The measured runs (Figure 4) align with the runtime model above, cutting the wall-clock time by about 3 to 4× at 16-way parallelism.
file: `docs/docs/blog/posts/2026-07-30-parallel-proposals/index.md`
> Its generalization gap (the drop from validation score to test score) was nine points, against only two for 2×4.
limits: two tasks; best settings were 2×2 (LiveBench-Math) and 8×1 (HoVer), i.e. the headline is the best setting per task; number of seeds not stated; proposer gpt-5-mini; 512 and 64 concurrent workers; speedup bounded by the evaluation worker pool.

### 9. finding: Naively raising the reflection batch from 3 to 100 dropped Formula accuracy from 87.0% to 72.5% ("context overload"); hierarchical aggregation (Combee) avoids it
file: `docs/docs/blog/posts/2026-04-09-gepa-at-scale-with-combee/index.md`
> The degradation is dramatic. On the Formula financial reasoning benchmark, scaling from default batch size 3 to 100 drops accuracy from **87.0% to 72.5%** for prompt learning methods.
file: `docs/docs/blog/posts/2026-04-09-gepa-at-scale-with-combee/index.md`
> When the aggregator must distill many reflections at once, it performs lossy compression — retaining broad, generic patterns while discarding the specific, high-value insights that drive downstream performance.
file: `docs/docs/blog/posts/2026-04-09-gepa-at-scale-with-combee/index.md`
> We evaluate Combee on top of GEPA for domain-specific benchmarks, using DeepSeek-V3.1 as the base LLM.
limits: none stated in the post beyond base model DeepSeek-V3.1 (and GPT-OSS 120B for one transfer check); trial counts and Combee's own numbers are in figures and the linked paper, not the text.

### 10. technique: Combee reflection: duplicate each feedback record p=2 times, shuffle, split into ⌊√n⌋ groups, reflect per group, then one reduce call merges the group proposals; it falls back to a single call when n < 4
file: `src/gepa/proposer/reflective_mutation/combee.py`
> 1. **Augmented shuffle** (§3.2): duplicate each reflection record ``p`` times
>    (``duplication_factor``) and shuffle the augmented list with a seeded RNG.
> 2. **Split** into ``k = ⌊√n⌋`` groups (``n`` = number of original records).
> 3. **Level-1 (Map)**: one reflection-LM call per group, each proposing an
>    updated instruction from its subset of feedback.
> 4. **Level-2 (Reduce)**: one final LM call synthesizing the ``k`` intermediate
>    proposals into a single instruction (``aggregation_prompt_template``).
file: `src/gepa/proposer/reflective_mutation/combee.py`
> With ``n < 4`` (so ``k = 1``) ComBEE degenerates to the standard single-call
> reflection
file: `src/gepa/proposer/reflective_mutation/combee.py`
> duplication_factor: int = 2,

### 11. finding: A correctness-only score on KernelBench drove the optimizer to a prompt that wraps the reference implementation: pass@1 ~0.87 while real speed gains collapsed to about baseline
file: `.claude/skills/gepa-optimize-anything/references/gotchas.md`
> Real
> example (KernelBench, gepa backend): a correctness-only score drove the optimizer to a prompt that
> tells the model to **wrap the reference implementation** — always "correct", zero real work. Result: pass@1 ~0.87 but the actual goal (fast kernels) collapsed to ~base.
file: `.claude/skills/gepa-optimize-anything/references/gotchas.md`
> Mitigation: a **gated objective** — score 0 unless valid+correct, then increasing in the thing you
> care about
limits: single anecdotal run reported in a skill reference; no trial count or setup details.

### 12. idea: The best candidate selected on a validation set is an optimistically biased estimate (winner's curse); use more validation examples and several samples per stochastic eval, and report a separate held-out test score
file: `.claude/skills/gepa-optimize-anything/references/gotchas.md`
> In generalization mode the chosen candidate is the **max** over many candidates scored on `valset`.
> With noisy (especially N=1) scores over few examples, that max is optimistically inflated — it can sit
> well above true generalization (e.g. a selected best of 0.87 with runner-up 0.60 and median 0.57).
file: `.claude/skills/gepa-optimize-anything/references/gotchas.md`
> But scoring the final candidate on a
> held-out `test_set` gives you an *honest* number to report

### 13. finding: With 30 expert annotations, reflective prompt optimization raised held-out accuracy on a subjective lead-scoring task by a mean 42.9 pp across eleven models, and all exceeded 90% consistency over ten runs
file: `docs/docs/blog/posts/2026-09-17-bridging-the-subjectivity-gap/index.md`
> Every model gained accuracy (mean **+42.9pp**); several open-weight models matched or beat larger proprietary ones after optimization. Consistency, measured as modal answer rate over ten runs, rose above **90%** for all eleven.
file: `docs/docs/blog/posts/2026-09-17-bridging-the-subjectivity-gap/index.md`
> In our case, 30 annotations earned us an average of **42.9** percentage points of task accuracy.
file: `docs/docs/blog/posts/2026-09-17-bridging-the-subjectivity-gap/index.md`
> Optimized prompts averaged **15.4%** higher cost per lead (longer context).
limits: guest post by a vendor (Sutro) on one in-house task; eval-set size not given in the text; starting prompt was deliberately short; authors list hard-case annotation sets and scorer quality as the main limits.
