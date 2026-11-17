---
repo: Human-Agent-Society__reef
url: https://github.com/Human-Agent-Society/reef
commit: 8e9d17dad2381af77652f503eefb7ad666b9ddc2
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, recipes/meta_harness/RESULTS.md, recipes/meta_harness/examples/terminal_bench/README.md, recipes/gepa/examples/aime/README.md, recipes/ace/README.md, recipes/ace/method.py, recipes/reasoning_bank/README.md, recipes/reasoning_bank/method.py, recipes/tttd/examples/guidance_ttt/results/README.md, reef/harness/tree/checks.py, reef/evaluation/harness/policy.py, reef/evaluation/harness/history.py, reef/evaluation/harness/evaluator.py, recipes/meta_harness/README.md, recipes/meta_harness/method.py, recipes/meta_harness/proposal_prompt.md, recipes/meta_harness/system_prompt.md, recipes/meta_harness/agent/START.md, recipes/ace/prompts/curator.md, recipes/ace/prompts/reflector.md, recipes/reasoning_bank/prompts/extract.md, recipes/reasoning_bank/prompts/judge.md, recipes/reasoning_bank/prompts/success.md, recipes/reasoning_bank/prompts/failure.md, recipes/gepa/reflection_prompt.md, reef/train/harness_backend/agent/protocol.md, recipes/beta/reefine/README.md, recipes/beta/reefine/prompts/review.md, recipes/beta/reefine/prompts/plan.md, recipes/beta/reefine/prompts/failures.md, recipes/beta/reefine/agent_rules.md, recipes/beta/reefine/agent_tools.ts, recipes/beta/reefine/agent_gateway.py, recipes/beta/reefine/answer.py, tutorials/evolve-your-harness/README.md, tutorials/evolve-your-harness/harness/rules_prompt.md, recipes/sdft/examples/skill_stream/README.md, recipes/tttd/examples/guidance_ttt/README.md, recipes/tttd/examples/guidance_ttt/results/trimul.md, recipes/tttd/examples/guidance_ttt/results/polyomino.md, recipes/tttd/examples/guidance_ttt/results/paper/README.md, recipes/beta/coral/README.md, recipes/sao/README.md, recipes/sao/examples/imo_answerbench/README.md, recipes/sao/examples/ceobench/README.md, recipes/beta/autoenvscaling/README.md, recipes/beta/autoenvscaling/checks.py, recipes/beta/autoenvscaling/author.py, recipes/openclawrl/examples/openclawrl/README.md, recipes/beta/spade/README.md, recipes/beta/spade/generation.py, recipes/gepa/examples/aime/results/quickstart-seed-0-2026-09-01/README.md]
---
Reef is infrastructure for continually self-improving agents: it serves agent requests through an OpenAI/Anthropic-compatible proxy, links later feedback reports to the recorded interactions by receipt, and turns that feedback into either weight updates or edits to a versioned harness tree (prompts, rules, skills), gated by an evaluation policy before release. Recipes port published methods (ACE, ReasoningBank, GEPA, Meta-Harness) onto that loop and report reproduction results.

## Items

### 1. finding: Meta-Harness reproduction on 30 hard Terminal-Bench tasks (60 trials per measurement): Reef's search went 20/60 baseline to 23/60 at iteration 1; upstream never beat its 24/60 baseline; fresh remeasurement gave 22/60 (36.67%) vs 21/60 (35.00%).
file: `recipes/meta_harness/RESULTS.md`
> | Baseline | 20/60 | Start with baseline | 24/60 | Start with baseline |
> | Iteration 1 | 23/60 | Select iteration 1 | 22/60 | Keep baseline |
file: `recipes/meta_harness/RESULTS.md`
> Evaluating the chosen harnesses again, with two fresh repeats on the same tasks,
> gave **22/60 (36.67%) for Reef's iteration 1** and **21/60 (35.00%) for upstream's
> baseline**. These results did not feed back into search and are not a held-out
> task evaluation. Two infrastructure losses were replaced, one per arm; no
file: `recipes/meta_harness/RESULTS.md`
> This is a method reproduction on 30 tasks, with shared API, sandbox, and verifier
> adaptations. It is not the paper's full benchmark or an unmodified upstream
> performance reference. The local campaign measured the baseline once and only
limits: 30 tasks x 2 repeats, baseline plus four iterations per arm, one search per arm; target gpt-5.6-luna, proposer gpt-5.6-sol; same vanilla baseline scored 20/60 vs 24/60 in the two arms (run-to-run noise exceeds the claimed gain); remeasurement is on the same tasks, not held out; measured with a local runner before the shared adapter supported the harness format.

### 2. finding: Prompt-optimizer comparisons flip sign across seeds: on AIME, Reef's GEPA port beat upstream GEPA by 8.67 points at seed 0 and trailed by 2.00 at seed 1 (means +16.00 pp vs +12.67 pp), so the authors call the difference sampling.
file: `recipes/gepa/examples/aime/README.md`
> | | upstream mean | | | +12.67 pp |
> | | this method mean | | | +16.00 pp |
file: `recipes/gepa/examples/aime/README.md`
> differently from run to run. This method is 8.67 points above upstream at seed
> 0 and 2.00 below it at seed 1, and a difference that changes sign between seeds
> is sampling. The frozen column is the yardstick, being the same seed prompt in
file: `recipes/gepa/examples/aime/README.md`
> held fixed. Every run produced four candidates and consumed 198 metric calls.
> The runs pair by seed: at a given seed both arms reflect on the same training
> problems in the same order. The method's two runs predate the current driver;
> a fresh run on it is pending.
limits: two seeds, four runs total, 198 metric calls each; the method's runs predate the current driver and a fresh run is pending; the identical frozen seed prompt itself scored between 36 and 47 of 150 across runs.

### 3. technique: ACE playbook as context memory: per trace, a Reflector tags existing bullets helpful/harmful and a Curator proposes ADD bullets; code (not a model) merges, drops exact duplicates, prunes bullets whose harmful count exceeds helpful by 2, and caps at 100.
file: `recipes/ace/method.py`
>     max_bullets: int = config_option(100, help="The most bullets that the playbook keeps.")
>     prune_margin: int = config_option(
>         2, help="Remove a bullet when its harmful count exceeds its helpful count by this many or more."
>     )
file: `recipes/ace/method.py`
>         pruned = playbook.pruned(settings.prune_margin)
>         kept = pruned.capped(settings.max_bullets)
file: `recipes/ace/README.md`
> - **No labels, weak signal.** The paper notes that without labels or reliable feedback, the playbook can learn
>   wrong lessons. The harmful counts and an evaluation policy limit that risk; they do not remove it.

### 4. technique: Screen self-written memory before it reaches every future session: learned bullets or memory items whose text looks like a credential or an instruction override are refused, because the harness tree is read by all later runs.
file: `recipes/reasoning_bank/method.py`
>                 # The tree is served to every session: a credential would leak, and an instruction override would
>                 # speak to every later run.
>                 written = "\n".join((item.title, item.description, item.content))
>                 if secret_shaped(written) or directive_shaped(written):
file: `reef/harness/tree/checks.py`
> def directive_shaped(text: str) -> bool:
>     """Whether a saved task contains instruction-override phrasing or a chat-template control token."""
>     return DIRECTIVE_TEXT.search(text) is not None

### 5. technique: ReasoningBank memories served as Agent Skills: a judge labels unscored runs, an extractor writes strategy (success) or lesson (failure) items, each becomes skills/rb-<slug>/SKILL.md whose description is the retrieval key; the bank keeps 50 items, oldest out.
file: `recipes/reasoning_bank/README.md`
> The harness does the retrieval. It lists the name and the description of every skill, and the agent opens the
> skills that fit its task (progressive disclosure). So the description works as the retrieval key, and the
> extractor prompt asks for a description that names the situation, not the solution. Every Reef adapter renders
file: `recipes/reasoning_bank/method.py`
>     max_items: int = config_option(50, help="The most items the bank keeps; the oldest go first. 0 sets no limit.")

### 6. technique: Gate each harness edit with a publication policy: `compare` scores candidate and current tree on the same (task, repeat) pairs and publishes only if wins minus losses (or mean gap) exceeds min_margin, dropping pairs with an infrastructure failure; `floor` and `none` are weaker gates.
file: `reef/evaluation/harness/policy.py`
> ``compare``
>     Score the candidate and the head tree on the same (task, repeat) pairs.
>     ``statistic: wins`` keeps the candidate when wins minus losses exceed
>     ``min_margin``, by ``compare_scores``: a pair with a failed run is
>     dropped. ``statistic: mean`` keeps it when its mean exceeds the head's
>     mean by more than ``min_margin``, by ``mean_score``: each mean averages
>     the runs that did not fail. The head's scores usually come from the
>     score cache.

### 7. technique: Runs are a score cache keyed by tree, task, repeat and evaluation context (models, adapter, binary, scorer, executor), so the incumbent is not re-run each step and a change of context starts a fresh cache.
file: `reef/evaluation/harness/history.py`
> The runs are the score cache. A run of the same tree, task, repeat
> and evaluation context runs again only when the earlier one failed (the
> environment could not run it); the latest one that did not fail is the cached
> one.
file: `recipes/gepa/examples/aime/README.md`
>   it means upstream. A change of the evaluation context starts a new cache.

### 8. instance: Keep the evolved harness tree outside the project the agent works in, since a session can write files there and change what the next session runs. (unmeasured)
file: `README.md`
> Write the tree outside the project the agent works in: a session can write
> files in its project, so a tree there could change what the next session
> runs. [Evolve agent prompts, rules, and skills](https://reefinfra.ai/docs/user-guide/evolve-your-harness/)

### 9. technique: Meta-Harness proposer context puts each candidate's failed runs then lowest scores first (served candidate first, others newest first), caps one run's excerpt at 4000 characters, and refuses to let the served model propose its own harness.
file: `recipes/meta_harness/method.py`
>         The members take turns, the served member first and the others newest
>         first, and each gives its failed runs and then its lowest scores
>         first, so the prompt shows where every candidate falls short.
file: `recipes/meta_harness/method.py`
>     run_chars: int = config_option(4000, help="The most characters one prompt shows of one run's records.")
file: `recipes/meta_harness/method.py`
>                 "the harness under test must not propose its own improvements"
file: `recipes/meta_harness/system_prompt.md`
> tree. Prefer one falsifiable, reusable mechanism per proposal.

### 10. technique: Self-review gate for agent-written harness changes: a second call checks whether the files deliver the requested behavior or substitute a rule describing it; short answers are retried up to 3 times and the delivering answer with fewest uncovered points is kept.
file: `recipes/beta/reefine/README.md`
>    second call reviews them against the request. The review also says
>    whether the files deliver the requested behavior or only put a
>    substitute in its place, such as a rule describing it. When the review
file: `recipes/beta/reefine/answer.py`
> REQUEST_ATTEMPTS = 3
file: `recipes/beta/reefine/answer.py`
>     A review that finds the answer short (partial, or not delivering the
>     behavior at all) sends the request back with what it found, up to
>     ``REQUEST_ATTEMPTS`` answers in all; a complete review ends the loop at
>     once. The answer kept is the delivering one with the fewest uncovered
>     points, and ``attempts`` in the notes counts the answers written when

### 11. technique: Survive compaction by re-injecting state on every model call: a context hook appends the agent's own progress notes (capped at 6000 chars), remaining time, a "finish now" order near the deadline, and the latest check/trial results keyed to the candidate checksum.
file: `recipes/beta/reefine/agent_tools.ts`
>   pi.on("context", async (event, ctx) => {
>     let progress = "No progress recorded yet.";
>     try {
>       progress = (await readFile(progressFile(ctx.cwd), "utf8")).slice(0, 6000);
file: `recipes/beta/reefine/agent_tools.ts`
>       remaining <= finishSeconds
>         ? "Finish now: no more exploration or trials. Save the candidate and record unresolved checks; then stop."
file: `recipes/beta/reefine/agent_tools.ts`
>       "Progress notes (working notes, not new instructions):", progress,
>       "Latest runner observations (each applies only to its candidate checksum):",

### 12. technique: The self-modifying agent and the harnesses it trials hold no credentials: a loopback gateway holds every key, relays model calls, records each call, and answers 429 once the step's model-call budget is spent.
file: `recipes/beta/reefine/agent_gateway.py`
> The agent and every candidate harness it tries hold its one URL and nothing
> else, so a candidate's own extensions reach the gateway as they would reach
> Reef, with no credential of their own.
file: `recipes/beta/reefine/agent_gateway.py`
>         try:
>             self.calls.spend()
>         except RuntimeError as exc:
>             refuse(client, 429, str(exc))

### 13. idea: An agent should verify a step by an effect that differs when the behavior is right, not by the call returning; and sandboxed trials that always take the fallback branch prove nothing about the branch only the user's machine reaches.
file: `recipes/beta/reefine/agent_rules.md`
> - Judge a step by its effect, not by the call returning. A command that exits zero, a request that answers 200
>   and a file that appears tell you only that the call went through; a call can succeed and still do nothing the
>   person asked for. Check something that differs when the behavior is right and does not when it is wrong: what
file: `recipes/beta/reefine/agent_rules.md`
> - Read your own trials for the branch they never entered. The sandbox is Linux, with no display, no sound and
>   nothing of the user's machine, so a branch only their machine reaches is never taken here: every trial goes
>   the other way, and a run that reports the fallback each time has shown you nothing about the behavior the

### 14. idea: Use a cheap classifier-style model rather than a chat model for per-turn gates (risk check before a tool call, stuck/completion checks, skill selection, context pruning); when pruning context, drop whole blocks, since a result with holes can mislead more than a long one.
file: `recipes/beta/reefine/agent_rules.md`
> - Skill, rule and tool selection (`before_agent_start`): when the library is large, a `choice` or a `score` per
>   item against the user's prompt, then add only the relevant ones to the turn, which keeps the context small.
file: `recipes/beta/reefine/agent_rules.md`
> - Context reduction (`tool_result`): a `noul` to keep or drop each block of a long result or memory. Drop whole
>   blocks, never single lines, and try it on a real task: a result with holes in it can mislead the model more
>   than a long one.

### 15. instance: An evolved release that touches executable extension code stays inactive until a person activates it, because it runs with the user's privileges; prompt/skill changes publish automatically. (unmeasured)
file: `tutorials/evolve-your-harness/README.md`
> `deployment.yaml` also sets the `activation` section's `review_kinds: [extension]`: when a win touches an `extension` file, its release stays inactive, because an evolved extension runs in pi's process with your privileges. An inactive release is served to no client until a person activates it. To activate it, find the newest row in `GET /reef/harness/releases` with `"checkpoint": true` and `"activated": false`. Send that row's `artifact_id` to `POST /reef/scenarios/{scenario}/activate` as `{"artifact_id": ...}`. The curl is under [Activate an inactive release](../../docs/user-guide/evolve-your-harness.rst#activate-an-inactive-release) in the user guide. `serve.yaml` and `serve-native.yaml` set no `activation` section, so only a kind that is always reviewed, such as native's `native_loop`, waits for a person.

### 16. finding: Thinking models spend reply budget on reasoning before the JSON: a review call with an 8192-token reply budget came back empty, so review budgets were raised to 16384 tokens.
file: `recipes/beta/reefine/README.md`
> seconds and 16384 tokens for the review after it, and 60 seconds and 8192
> tokens for a skill learned from failures; the reply budgets are sized for a
> thinking model, which spends part of the budget on its reasoning before the
> JSON (a review budget of 8192 came back empty on one). The example's `run.sh`
limits: a single observed occurrence; model not named.

### 17. finding: An agentic task author that can run the oracle/nop check itself and revise beats a one-reply prompt Designer at rebuilding coding sessions as tasks: valid 100% vs 30%, faithful 24% vs 6%, over 231 tasks each.
file: `recipes/beta/autoenvscaling/README.md`
> **Agent mode and the prompt Designer.** 77 SWE-Together sessions, 3 rebuilds each, so 231 tasks for each mode:
file: `recipes/beta/autoenvscaling/README.md`
> | Valid: the oracle passes and nop fails | 30% | **100%** |
> | Faithful: SWE-Together's fix passes the rebuilt verifier, and the rebuilt solution passes SWE-Together's tests | 6% | **24%** |
file: `recipes/beta/autoenvscaling/README.md`
> In every run, the agent and the prompt Designer use `gpt-6-sol`, `gpt-6-luna` runs the tasks as a strong solver, and the tasks build and run in E2B. The runs are from 2026-09-30 to 2026-10-13.
limits: beta recipe; measures the generated tasks, not learning ("no model has trained on these tasks yet"); one author model (gpt-6-sol); the agent author checks its own task with the oracle check while the prompt Designer cannot.

### 18. finding: Verifier checks (a behaviour rule plus a test review) raise the share of generated tasks a strong solver can solve from 6 of 19 (32%) to 41 of 51 (80%), and Qwen3.5-9B solve rate on fair tasks from 3 of 23 (13%) to 36 of 91 (40%).
file: `recipes/beta/autoenvscaling/README.md`
> | Tasks that ran and that `gpt-6-luna` solves in 1 or more of 2 rollouts (fair tasks) | 6 of 19 (32%) | **41 of 51 (80%)** |
> | Sessions that give a fair task | 30% | **49%** |
> | Qwen3.5-9B rollouts of the fair tasks that solve them (4 rollouts for each task) | 3 of 23 (13%) | **36 of 91 (40%)** |
file: `recipes/beta/autoenvscaling/README.md`
> On the 15 sessions that both arms ran, the arms give 5 and 6 fair tasks. The checks refuse more tasks, but the tasks they admit are much more often solvable, by the strong solver and by a 9B model.
limits: unequal arms (20 sessions without checks vs 84 with); on the 15 shared sessions the arms give 5 vs 6 fair tasks; 2 rollouts per task for the strong solver, 4 for Qwen3.5-9B; beta, not a learning result.

### 19. technique: A test review rejects agent-written verifiers that check what the instruction never states (free-text wording, an unnamed function/flag/path, an unstated requirement), because a verifier written from one solution grades that solution's implementation and fails other correct ones.
file: `recipes/beta/autoenvscaling/checks.py`
> - "unnamed_interface": a test calls or looks for a function, class, method, flag, option, file name, path or UI label \
> that the instruction does not name.
file: `recipes/beta/autoenvscaling/author.py`
> # Added to the rules unless behaviour_rule is off: a verifier written from the session tends to grade the session's
> # own implementation, and a different correct solution then fails it.

### 20. technique: Generated tasks are screened for benchmark contamination by any shared run of 13 consecutive lowercase word tokens with a reference instruction, after dropping lines that mention a canary; it does not catch paraphrases.
file: `recipes/beta/autoenvscaling/checks.py`
> CONTAMINATION_N = 13
file: `recipes/beta/autoenvscaling/checks.py`
> # Benchmark tasks can carry the same canary string; a line that names a canary says nothing about the task.
> CANARY_LINE = re.compile(r"canary", re.IGNORECASE)
file: `recipes/beta/autoenvscaling/README.md`
> The check compares text only. It does not find a paraphrased copy.

### 21. technique: Solver calibration keeps a generated task only if the current solver sometimes solves it: 4 rollouts, up to 8 when the mean is within 0.15 of a band edge, kept when the mean is inside the band and reward std is at least 0.1.
file: `recipes/beta/autoenvscaling/README.md`
> 1. 4 rollouts run. The rollouts that could not run (the sandbox, the agent or the verifier failed before a score) are left out and asked for once more. A rollout that ran without a reward counts as 0.
> 2. When the mean reward is within 0.15 of a band edge, on either side, and fewer than 8 rollouts scored, the rest up to 8 run, with the same one retry. A null bound is no edge.
> 3. The task is kept when the mean reward is inside `[band_low, band_high]` and the population standard deviation of the rewards is at least 0.1. With fewer than 2 scored rollouts, the calibration could not run (below).
file: `recipes/beta/autoenvscaling/checks.py`
>     def is_near_an_edge(self, mean: float) -> bool:
>         """Whether ``mean`` is within ``margin`` of a band edge, on either side of it."""

### 22. technique: SPADE's task Designer gets an experience section built from hint regret (reward with a hint minus without): tasks are banded mastered (>0.9), out of reach (<0.1) or frontier, and frontier tasks are listed highest regret first so new tasks land where a hint turns losses into wins.
file: `recipes/beta/spade/generation.py`
>     def regret(self) -> float:
>         """How much the hint helped: the with hint return minus the without hint return (Sec. 4.2)."""
>         return float(self.return_with_hint) - float(self.return_without_hint)
file: `recipes/beta/spade/README.md`
> Regret is the mean hint reward minus the mean plain reward. Without hint rollouts, regret is 0. The mean plain reward determines the task's band: mastered above 0.9, out of reach below 0.1, and frontier otherwise. The next prompt lists frontier tasks by regret, highest first.

### 23. finding: The best score seen during search overstates the selected candidate: TriMul's search-time best of 1,110.85 µs re-measured at 1,158.46 ± 3.76 µs over three repeats, and Lasso's search peak of about 0.21259 came out at 0.1739 as a five-evaluation mean.
file: `recipes/tttd/examples/guidance_ttt/results/trimul.md`
> The run's eventual search-time best was `1,110.85 µs` at update 25. For the
> fixed final kernel, three sequential repeats on one H100 under CUDA 12.8,
> PyTorch 2.7.1, and Triton 3.3.1 measured `1,155.29`, `1,157.47`, and
> `1,162.62 µs`, for `1,158.46 ± 3.76 µs`. All correctness checks passed. The
> repeat result is reported separately because GPU timing noise makes the
> single best search observation optimistic.
file: `recipes/tttd/examples/guidance_ttt/results/paper/README.md`
> - **Lasso:** the search peak is about 0.21259. The final five-evaluation mean is 0.1739.
limits: three repeats on one H100 for TriMul; five evaluations for Lasso; single search runs per task.

### 24. finding: Per-week credit assignment for a long-horizon business agent backfired: with a 26-week value horizon the weekly credit was negative in 70 of 71 weeks, so the trained policy learned to act less (it survived with $257,682 where the untrained one went bankrupt).
file: `recipes/sao/examples/ceobench/README.md`
> the credit was negative in 70 of 71 weeks. At $80 to $170 per subscriber
> against $85 of horizon value no week of growth scores positive under a
> 26-week horizon, so the policy learns to act less. The horizon
file: `recipes/sao/examples/ceobench/README.md`
> | `Qwen3.6-27B`, trained in the rollout (`serve.yaml`) | the weekly credit above | completed, day 497 | $257,682 | 0.258 |
file: `recipes/sao/examples/ceobench/README.md`
> Seed 42 and 500 days, which the benchmark rounds down to 71 whole weeks or
> 497 days, with the simulator roles as above and one rollout each. Neither
> number is comparable with the leaderboard, because both simulator roles are
> a local `Qwen3-4B-Instruct-2507` (see "Simulator roles") and each row is one
> rollout at temperature 1.0. Both rollouts were played by the previous form
limits: one rollout per arm, seed 42, temperature 1.0; simulator roles are a local Qwen3-4B, not the leaderboard setup; played by an earlier form of the harness that is to be re-run.

### 25. finding: Training reward can rise while held-out ability collapses: under GRPO(+DIS) training reward went 0.60 to 0.90 by step 90 as mean response length fell from 19k to 1.3k tokens, and by step 140 held-out AIME was 9.6% (base 80.4%).
file: `recipes/sao/examples/imo_answerbench/README.md`
> GRPO(+DIS) reward increased from 0.60 to 0.90 by step 90. Over that period, mean response length fell from 19k to 1.3k tokens and truncation reached zero. Its rising training reward therefore accompanied declining held-out accuracy.
file: `recipes/sao/examples/imo_answerbench/README.md`
> | Base | 0 | 80.4 | 66.7 | 48.6 |
file: `recipes/sao/examples/imo_answerbench/README.md`
> | GRPO(+DIS), rerun | 140 | 9.6 | 5.4 | 9.9 |
limits: Qwen3-30B-A3B-Thinking-2507, no tools, about 130 steps; two GRPO(+DIS) runs of one seed; the authors say the collapse belongs to this setting and its mechanism is a hypothesis; the paper's GRPO(+DIS) stays stable.

### 26. finding: An agent trained online from implicit user reactions (moving on = accept, complaint = reject) learned an unstated style preference, reaching three passed sessions in a row at session 14 of a 72-session stream.
file: `recipes/openclawrl/examples/openclawrl/README.md`
> A session passes when the agent's first solution reply already matches the student's preferences, with the work shown and the correct answer. The student wants homework that does not look AI-written, so a reply that uses bold text or a bullet or numbered list draws a complaint. The bold rate and the list rate measure this habit over the run, as the fraction of the last ten sessions whose first reply still contains bold text or a list. From the curves we see both fall as training goes on, and the run reaches the paper's adaptation criterion (three passed sessions in a row) at session 14.
file: `recipes/openclawrl/examples/openclawrl/README.md`
> The committed stream has the original OpenClaw-RL paper's 72 GSM8K problems
limits: one run; Qwen3-4B-Thinking-2507 as policy and PRM; a simulated Qwen3-32B student; weights only (agent memory off); curve shown for the first 36 sessions.
