---
repo: gepa-ai__gepa
url: https://github.com/gepa-ai/gepa
commit: 8c7b697a71977980afc7537dac0881e784eef99f
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, docs/docs/blog/posts/2026-02-18-automatically-learning-skills-for-coding-agents/index.md, docs/docs/blog/posts/2026-10-06-named-failure-modes/index.md, docs/docs/blog/posts/2026-09-29-optimize-cheap-deploy-strong/index.md, docs/docs/blog/posts/2026-07-30-parallel-proposals/index.md, docs/docs/blog/posts/2026-04-09-gepa-at-scale-with-combee/index.md, docs/docs/blog/posts/2026-09-17-bridging-the-subjectivity-gap/index.md, docs/docs/blog/posts/2026-03-17-confidence-adapter-benchmark/index.md, docs/docs/blog/posts/2026-05-11-learning-fast-and-slow/index.md, src/gepa/strategies/instruction_proposal.py, src/gepa/strategies/acceptance.py, src/gepa/strategies/candidate_selector.py, src/gepa/proposer/reflective_mutation/reflective_mutation.py, src/gepa/proposer/reflective_mutation/combee.py, src/gepa/proposer/merge.py, src/gepa/gepa_utils.py, .claude/skills/gepa-optimize-anything/references/gotchas.md, docs/docs/blog/posts/2026-02-18-introducing-optimize-anything/index.md, docs/docs/blog/posts/2026-07-22-optimize-anything-omni/index.md, docs/docs/guides/claude-cli-as-proposer.md, docs/docs/guides/gskill.md, docs/docs/guides/batch-sampling.md, docs/docs/guides/faq.md, docs/docs/guides/candidate-selection.md, .claude/skills/gepa-optimize-anything/SKILL.md, .claude/skills/gepa-optimize-anything/references/writing_evaluators.md, src/gepa/oa/engines/autoresearch.py, src/gepa/oa/engines/meta_harness.py, src/gepa/oa/sandbox.py, src/gepa/oa/eval_server.py, src/gepa/oa/ensemble.py, src/gepa/oa/proposers/claude_code_agent.py, src/gepa/strategies/component_selector.py, src/gepa/gskill/gskill/swe_fitness_fn.py, src/gepa/gskill/gskill/train_optimize_anything.py, examples/arc_agi/README.md]
deepened: 2026-11-16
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

### 14. finding: Evolving the whole agent (code, sub-agents, control flow, prompts) from a 10-line seed into a 300+ line system raised Gemini 3 Flash on ARC-AGI v1 public test from 32.5% to 89.5% at about twice the cost per task
file: `docs/docs/blog/posts/2026-02-18-introducing-optimize-anything/index.md`
> **Key result:** Using the same underlying model (Gemini 3 Flash), `optimize_anything` improves ARC-AGI v1 public test accuracy from 32.5% to **89.5%** by evolving the entire agent architecture, achieving gains that typically require significant manual iteration.
file: `docs/docs/blog/posts/2026-02-18-introducing-optimize-anything/index.md`
> The seed is a 10-line naive agent; GEPA evolves it into a 300+ line system with rule induction, code verification, iterative refinement, and structured fallbacks. It nearly triples Gemini Flash's ARC-AGI accuracy at just twice the cost per task.
file: `examples/arc_agi/README.md`
> GEPA optimizes the agent's Python code (not a prompt) — the agent can make up to 10 LLM calls per problem.
limits: single run reported, no seeds or trials stated; train and val are 200 problems each from the training split, test is the evaluation split; the agent is capped at 10 LLM calls per problem.

### 15. finding: Changing only the system prompt raised gpt-4.1-mini on AIME 2025 from 46.67% to 60.00% (trained on AIME 2022–2024)
file: `docs/docs/blog/posts/2026-02-18-introducing-optimize-anything/index.md`
> **Key result:** Pure prompt optimization improves gpt-4.1-mini from 46.67% to **60.00%** on AIME 2025, a 13.3 percentage point gain from changing only the system prompt.
file: `docs/docs/blog/posts/2026-02-18-introducing-optimize-anything/index.md`
> We optimize a system prompt for gpt-4.1-mini by *training* on [AIME](https://en.wikipedia.org/wiki/American_Invitational_Mathematics_Examination) 2022–2024 math competition problems and *testing* on AIME 2025.
limits: one run; AIME 2025 is a small test set (number of problems and trials not stated in the post).

### 16. finding: Optimizing one shared candidate across many related tasks (multi-task mode) beat dedicated single-task runs on the 10 KernelBench problems re-run from scratch, converging faster and solving more at every speedup threshold
file: `docs/docs/blog/posts/2026-02-18-introducing-optimize-anything/index.md`
> To gauge the effectiveness of cross-task learning, we take the 10 problems where multi-task mode performed best and re-optimize each from scratch in single-task mode to see whether a dedicated single-task run can beat the multi-task result. The graph below shows that a multi-task mode converges faster and solves more problems across all speedup thresholds.
file: `docs/docs/blog/posts/2026-02-18-introducing-optimize-anything/index.md`
> **Key result:** 87% of GEPA-generated kernels match or beat the baseline, with 25% achieving 20%+ speedups.
limits: the 10 problems were chosen as those where multi-task mode did best (selection favours multi-task); V100 32 GB; gpt-5 proposer; 4 KernelBench problems excluded for OOM; numbers only in figures.

### 17. finding: No single optimizer dominated Frontier-CS (per-problem wins GEPA 3, AutoResearch 3, Meta-Harness 4), and handing a plateaued candidate to a fresh optimizer usually broke through; the "omni" composition beat every standalone optimizer at a matched $20 budget (best 63.2 vs 55.4)
file: `docs/docs/blog/posts/2026-07-22-optimize-anything-omni/index.md`
> <strong>(b)</strong> But per problem, the winner is nearly a coin toss: GEPA wins 3, AutoResearch 3, Meta-Harness 4.
file: `docs/docs/blog/posts/2026-07-22-optimize-anything-omni/index.md`
> A single LLM call to the same model scores just **7.72** on average, versus 43.8–55.4 for the optimizers, so *some* optimizer is clearly essential.
file: `docs/docs/blog/posts/2026-07-22-optimize-anything-omni/index.md`
> We compared each engine run standalone against the corresponding <span class="gradient-code">omni</span> variant on Frontier-CS, under a matched **\$20** budget.
file: `docs/docs/blog/posts/2026-07-22-optimize-anything-omni/index.md`
> | GEPA | 43.8 | **61.8** | +18.0 (**+41%**) |
> | AutoResearch | 55.4 | **63.2** | +7.8 (+14%) |
> | Meta-Harness | 50.9 | **59.3** | +8.4 (+16%) |
file: `docs/docs/blog/posts/2026-07-22-optimize-anything-omni/index.md`
> The plateau one optimizer reaches is rarely the best the budget can buy: a *different* optimizer, seeded from the stuck candidate, usually keeps making progress.
limits: 10 Frontier-CS problems, $20 budget each, Claude Sonnet 4.6 (medium thinking) for all engines; number of seeds not stated; the plateau-switch evidence is shown for two problems (P0, P85).

### 18. technique: Adaptive engine switching: give the active optimizer a bounded eval slice, switch to the next engine after `patience` non-improving slices, share one hard eval budget, and always feed the running best forward so a regressing stage cannot poison a later one
file: `src/gepa/oa/ensemble.py`
> repeatedly gives the active engine a bounded eval slice, observes whether
>     that engine's aggregate ``Result.best_score`` improved the scheduler's
>     running best, and switches to the next engine after ``patience``
>     non-improving slices once ``min_evals_per_stage`` has been spent in the
>     current stage.
file: `src/gepa/oa/ensemble.py`
> All slices share ``server`` and therefore one hard eval budget. The running
>     best candidate is always fed forward, so a regressing slice cannot poison a
>     later engine.

### 19. technique: One eval server is the only path to scoring for every engine, including autonomous agents: it enforces the eval budget server-side (HTTP 429), shows agents train and val merged as one pool, and never holds the test split, so an agent cannot see or overfit it
file: `src/gepa/oa/eval_server.py`
> """Eval server: the single choke point for evaluation, budget, and tracking.
file: `src/gepa/oa/eval_server.py`
>     Status 429 when budget exhausted.
file: `src/gepa/oa/engines/autoresearch.py`
> Train/val handling: the agent sees one combined set. When the task has both
> train and val splits, both are materialized into ``train/<id>.json`` and
> ``eval.sh`` scores against the combined pool. The agent never knows val
> existed; the test set is sealed at the eval server's HTTP layer and is
> reachable only via the in-process Python API (used by the runner for
> held-out reporting).

### 20. technique: The autonomous-agent optimizer writes the agent an explicit keep-or-revert experiment loop in program.md, forbids editing the eval script, and re-prompts the same Claude session via `--resume` while budget remains, stopping when under $0.05 headroom
file: `src/gepa/oa/engines/autoresearch.py`
>         "4. **Keep or discard.** If the score improved over the best so far, "
>         "`cp candidate.txt best_candidate.txt`. "
>         "Otherwise `cp best_candidate.txt candidate.txt` to revert.\n"
file: `src/gepa/oa/engines/autoresearch.py`
>         f"- You cannot modify eval.sh or the server.\n- Focus on meaningful improvements each iteration.{exhaust_rule}"
file: `src/gepa/oa/engines/autoresearch.py`
> RALPH_CONTINUE_PROMPT = (
>     "Continue iterating on the candidate. Re-read program.md if needed. "
>     "Run ./eval.sh as appropriate. "
>     "Keep refining best_candidate.txt until you exhaust the budget "
>     "or genuinely cannot find another improvement."
> )
file: `src/gepa/oa/engines/autoresearch.py`
> _RALPH_MIN_HEADROOM_USD = 0.05

### 21. technique: Headless coding-agent proposers run in an OS jail (bubblewrap on Linux; only the work dir writable, network shared for the eval server), with web tools denied; on macOS `--permission-mode default` turns the allowlist into a strict whitelist because unlisted tools auto-deny in `--print` mode
file: `src/gepa/oa/sandbox.py`
> - ``work_dir``: the only writable path under ``/data``-style trees.
>
> Network namespace is shared with the host so the agent can reach
> ``localhost:<eval-server-port>`` and ``api.anthropic.com``. ``WebFetch`` /
> ``WebSearch`` are denied at the tool layer via :data:`DENY_WEB_TOOLS`.
file: `src/gepa/oa/sandbox.py`
>       default`` (via :func:`claude_settings_args`). ``default`` is what makes
>       the settings' ``permissions.allow`` whitelist enforce: in ``--print``
>       mode every unlisted tool auto-denies (no human to approve), so the
>       allowlist becomes a strict tool-layer whitelist layered on top of the
>       Seatbelt filesystem confinement.

### 22. technique: The agent-proposer skill bans parameter-only variants (constants, thresholds) in favour of new mechanisms, forbids delegating to subagents because constraints get lost, and makes the agent write a ≤30-line report per past iteration plus read per-example frontier winners to design combinations
file: `src/gepa/oa/engines/meta_harness.py`
> Run ONE iteration of candidate evolution. Do all work in the main session — do NOT delegate to subagents. Constraints get lost when you delegate, leading to parameter-only changes and skipped prototyping.
file: `src/gepa/oa/engines/meta_harness.py`
> The most common failure mode is creating candidates that are just parameter variants of existing ones. Check `evolution_summary.jsonl` for what's been tried — parameter sweeps (constants, thresholds, length caps, retry counts) almost always regress or tie.
file: `src/gepa/oa/engines/meta_harness.py`
> Check the reports directory (path in the task prompt's "Run directories" section). For each past iteration that has results in `evolution_summary.jsonl` but NO report, write one. Each report should be **<=30 lines** covering: what changed, which candidates improved/regressed and why, and a takeaway for future iterations.
file: `src/gepa/oa/engines/meta_harness.py`
>      The per-example frontier is the
>      strongest signal for *combination* candidates — when different
>      candidates win different examples, read both and design a new one
>      that fuses their mechanisms.

### 23. technique: A coding-agent proposer gets the parent candidate and reflective dataset as files on disk instead of in the prompt, plus a history.md rebuilt each iteration from per-iteration plans and scores; a missing output falls back to the parent so the acceptance test rejects it as a no-op
file: `src/gepa/oa/proposers/claude_code_agent.py`
> 2. Writes the parent candidate components, the reflective dataset, and the
>    components-to-update list as structured files in that subdir. Nothing goes
>    into the prompt body — ``claude`` reads everything from disk.
file: `src/gepa/oa/proposers/claude_code_agent.py`
>    body is parsed for a fenced ```` ``` ```` block (same convention
>    ``InstructionProposalSignature.output_extractor`` uses). Missing files fall
>    back to the original candidate text so GEPA's acceptance criterion just
>    rejects the no-op proposal.
file: `src/gepa/oa/proposers/claude_code_agent.py`
> 5. Copies the agent's ``<subdir>/plan.md`` into
>    ``iterations/<iter_id>/plan.md`` and rebuilds ``<run_dir>/history.md``
>    from the iterations tree so the next proposer call sees a chronological
>    log of every prior iteration's short plan + score outcome.
file: `src/gepa/oa/proposers/claude_code_agent.py`
> Write isolation across
> concurrent proposers is convention-only (claude is *instructed* to stay
> inside its own ``proposals/<subdir>/``)

### 24. technique: When feeding coding-agent rollouts to the skill-learning reflector, the problem is cut to 200 chars, the patch to 500, and long test output to its first and last 500 chars, while the agent trace is passed whole
file: `src/gepa/gskill/gskill/swe_fitness_fn.py`
>                     "Problem": problem[:200] + "..." if len(problem) > 200 else problem,
file: `src/gepa/gskill/gskill/swe_fitness_fn.py`
>                     "Patch": patch[:500] + "..." if len(patch) > 500 else patch,
>                     "Agent Trace": agent_trace,
file: `src/gepa/gskill/gskill/swe_fitness_fn.py`
>                     "Test Output": test_output[:500] + "..." + test_output[-500:]
>                     if len(test_output) > 1000
>                     else test_output,

### 25. instance: Skill learning offers a "loop" proposer that reflects on one failure at a time and then merges the per-failure skills, said to give more detailed skills at more LLM calls; the reflector prompt warns that adding skills blindly does not help (unmeasured)
file: `docs/docs/guides/gskill.md`
> This tends to produce more detailed skills since the reflection model focuses on one failure at a time, but it uses more LLM calls.
file: `src/gepa/gskill/gskill/train_optimize_anything.py`
> If any older skills are still helpful, include them as well. However, always keep the overall skills concise and comprehensive.
> Adding skills blindly will not help the agent, so only add skills that are actually helpful.

### 26. technique: For multi-component candidates (several prompts in one program), the default component selector mutates only one component per iteration, rotating round-robin per candidate
file: `src/gepa/strategies/component_selector.py`
>         pid = state.named_predictor_id_to_update_next_for_program_candidate[candidate_idx]
>         state.named_predictor_id_to_update_next_for_program_candidate[candidate_idx] = (pid + 1) % len(
>             state.list_of_named_predictors
>         )

### 27. idea: Size an optimization budget for about 15–20 proposals, scaled by the selection set (max_evals ≳ 15–20 × len(valset)); the commonest misuse is a run that stops after one proposal yet reports a "best" candidate
file: `.claude/skills/gepa-optimize-anything/SKILL.md`
> `max_evals` is the *main* control over how long the optimizer runs. Leave it at the default (100)
> with a large valset, or set it too low, and the run stops after a **single proposal**, then reports
> a "best candidate" that looks fine but is barely optimized.
file: `.claude/skills/gepa-optimize-anything/SKILL.md`
>   generalization (dataset + valset):  max_evals ≳ 15–20 × len(valset)    # scored & selected on valset
file: `.claude/skills/gepa-optimize-anything/SKILL.md`
>   a converged search can keep proposing cache-hitting candidates without consuming eval budget, so
>   `stop_at_score`/`max_token_cost` become mandatory, not optional.

### 28. idea: With an LLM judge as the evaluator, pass its written critique to the proposer, not just the rating; and return evaluator failures as low scores with error details rather than raising
file: `.claude/skills/gepa-optimize-anything/references/writing_evaluators.md`
> Tips: pin the judge (fixed model + temperature, ideally a stronger model than the one being
> optimized), give it a concrete rubric, and average a few judge calls if its ratings are noisy
> (this is the N>1 idea below). The critique is often more valuable to the proposer than the number.
file: `.claude/skills/gepa-optimize-anything/references/writing_evaluators.md`
> Rule of thumb: if a smart human reading only `info` could tell you *how to fix the candidate*, the
> proposer LLM can too. If `info` is just `{"score": 0.0}`, the search is blind.
file: `.claude/skills/gepa-optimize-anything/references/writing_evaluators.md`
> - Catch and *return* failures as low scores with `info["error_*"]`, rather than raising —

### 29. instance: Optimizer drift (copying training keywords into the prompt, changing a 1–5 rating scale) is countered by putting anti-overfit and task-preservation constraints into the evaluator feedback, or a reflection template asking for the smallest targeted edit (unmeasured)
file: `docs/docs/guides/faq.md`
> This is a known failure mode: the optimizer over-indexes on surface patterns (specific usernames, document titles, domain-specific terms) present in the training minibatch but not generalizable.
file: `docs/docs/guides/faq.md`
> GEPA's reflection LM can occasionally drift the task definition — for example, changing a 1–5 rating scale to 1–3, or altering an output schema.
file: `docs/docs/guides/faq.md`
> Make the **smallest possible targeted edit** to fix the identified failure mode.
> Preserve all existing correct behavior. Do not rewrite from scratch.
