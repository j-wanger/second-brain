---
repo: stanfordnlp__dspy
url: https://github.com/stanfordnlp/dspy
commit: c8176a8fa65e9772d9d44a33f464f4271c97b806
studied: 2026-11-16
files_read: [README.md, docs/docs/getting-started/program-dont-prompt.md, docs/docs/diving-deeper/rlm.md, docs/docs/diving-deeper/gepa-in-depth.md, docs/docs/diving-deeper/react.md, docs/docs/diving-deeper/adapters.md, docs/docs/diving-deeper/flex.md, docs/docs/learn/optimization/optimizers.md, docs/docs/api/optimizers/GEPA/overview.md, docs/docs/tutorials/output_refinement/best-of-n-and-refine.md, tests/reliability/README.md, dspy/predict/rlm.py, dspy/primitives/repl_types.py, dspy/predict/react.py, dspy/predict/react_v2.py, dspy/predict/refine.py, dspy/adapters/chat_adapter.py, dspy/teleprompt/gepa/gepa.py, dspy/teleprompt/gepa/instruction_proposal.py, docs/docs/diving-deeper/choosing-an-optimizer.md, docs/docs/diving-deeper/metrics-and-evaluation.md, docs/docs/diving-deeper/tools.md, docs/docs/diving-deeper/bootstrap-fewshot-family.md, docs/docs/diving-deeper/built-in-module-variants.md, docs/docs/tutorials/conversation_history/index.md, docs/docs/learn/programming/7-assertions.md, docs/docs/roadmap.md, docs/docs/getting-started/gepa-optimization.md, docs/docs/faqs.md, .agents/skills/writing-release-notes/SKILL.md, dspy/teleprompt/bootstrap.py, dspy/teleprompt/random_search.py, dspy/teleprompt/simba.py, dspy/teleprompt/simba_utils.py, dspy/teleprompt/avatar_optimizer.py, dspy/evaluate/auto_evaluation.py, dspy/clients/execution.py, dspy/clients/lm.py, dspy/predict/code_act.py]
deepened: 2026-11-16
---
DSPy is a framework for programming LM pipelines and agents as typed signatures and modules, with optimizers (MIPROv2, GEPA, BootstrapFinetune, etc.) that tune prompts, demos, code or weights against a metric.

## Items

### 1. idea: Declare LM steps as typed input/output signatures and let an optimizer tune the prompt per model against a metric, instead of hand-writing prompts; each step stays inspectable, swappable and tunable.
file: `docs/docs/getting-started/program-dont-prompt.md`
> We describe our tasks as structured inputs and outputs. Often, we compose multiple tasks into multi-step programs and agents where each piece stays independently inspectable, swappable, and tunable. DSPy handles prompt construction, context management, and optimization that tunes each step to improve the whole program.
file: `docs/docs/getting-started/program-dont-prompt.md`
> The optimizer tunes the prompt for any model you pick, so a small, cheap model can often match or beat a hand-prompted frontier one.

### 2. finding: MIPROv2 (auto="light") on a ReAct Wikipedia-search agent with 500 HotPotQA training pairs and gpt-4o-mini raised score from 24% to 51%.
file: `docs/docs/learn/optimization/optimizers.md`
> search from Wikipedia and then optimizing it using `dspy.MIPROv2` in the cheap `light` mode on 500
>         question-answer pairs sampled from the `HotPotQA` dataset.
file: `docs/docs/learn/optimization/optimizers.md`
>         An informal run similar to this on DSPy 2.5.29 raises ReAct's score from 24% to 51%.
limits: described as "an informal run similar to this" on DSPy 2.5.29; run count not stated, no seeds or variance reported; metric answer_exact_match.

### 3. finding: BootstrapFinetune on Banking77 classification (first 2000 examples, ChainOfThought, GPT-4o-mini) raised score from 66% to 87%; a MIPROv2 RAG tutorial reports 53% to 61% on StackExchange subsets.
file: `docs/docs/learn/optimization/optimizers.md`
>         An informal run similar to this on DSPy 2.5.29 raises GPT-4o-mini's score 66% to 87%.
file: `docs/docs/learn/optimization/optimizers.md`
>         # Load the first 2000 examples from the dataset, and assign a hint to each *training* example.
file: `docs/docs/learn/optimization/optimizers.md`
>         For a complete RAG example that you can run, start this [tutorial](../../tutorials/rag/index.ipynb). It improves the quality of a RAG system over a subset of StackExchange communities from 53% to 61%.
limits: "informal run" on DSPy 2.5.29; no trials or seeds stated; RAG setup only by link to tutorial.

### 4. technique: RLM keeps large inputs as REPL variables and shows the model only name, type, length and a head+tail preview; REPL output is cut to max_output_chars (default 10_000) head+tail with the true length and omitted count shown.
file: `docs/docs/diving-deeper/rlm.md`
> `dspy.RLM` keeps the context in the REPL as variables and shows the model only metadata: each variable’s name, type, length, and a short preview. The model pulls pieces into the prompt on demand by writing `print()` and code.
file: `dspy/primitives/repl_types.py`
>     def format_output(output: str, max_output_chars: int = 10_000) -> str:
>         """Format output with head+tail truncation, preserving true length in header."""
>         raw_len = len(output)
>         if raw_len > max_output_chars:
>             head_chars = max_output_chars // 2
>             tail_chars = max_output_chars - head_chars if max_output_chars > 0 else head_chars
>             omitted = raw_len - max_output_chars
>             output = output[:head_chars] + f"\n\n... ({omitted:,} characters omitted) ...\n\n" + output[-tail_chars:]

### 5. technique: A per-run, thread-safe sub-LLM call budget (default 50) counts each batched prompt separately; exceeding it raises an error fed back to the model telling it to aggregate in Python instead.
file: `dspy/predict/rlm.py`
>     def reserve(self, n: int = 1) -> None:
>         with self._lock:
>             if self._count + n > self._limit:
>                 raise RuntimeError(
>                     f"LLM call limit exceeded: {self._count} + {n} > {self._limit}. "
>                     f"Use Python code for aggregation instead of making more LLM calls."
>                 )
file: `dspy/predict/rlm.py`
>         max_llm_calls: int = 50,

### 6. instance: RLM separates a strong orchestrating model from a cheaper sub_lm for snippet reads, sandboxes generated code in Deno/Pyodide WASM with no filesystem or network, and runs an extract pass over the history if max_iters ends without SUBMIT. (unmeasured)
file: `docs/docs/diving-deeper/rlm.md`
> A common split pairs a strong model for planning with a cheap model for extraction, since reading one snippet is simpler than orchestrating the whole search.
file: `docs/docs/diving-deeper/rlm.md`
> The default `PythonInterpreter` executes Python in a Deno and Pyodide WASM sandbox with no filesystem or network access.
file: `docs/docs/diving-deeper/rlm.md`
> A model can exhaust `max_iters` without ever submitting final outputs. Rather than return nothing, `dspy.RLM` falls back to a second predictor, the `extract` step, which reads the variable metadata and the full REPL history and produces the signature’s output fields directly.

### 7. technique: GEPA's metric returns score plus textual feedback that goes verbatim into the reflection prompt; a bare float degrades to "This trajectory got a score of {n}"; perfect-score examples are dropped from the reflective minibatch.
file: `dspy/teleprompt/gepa/gepa.py`
>                 if hasattr(o, "feedback"):
>                     if o["feedback"] is None:
>                         o["feedback"] = f"This trajectory got a score of {o['score']}."
>                     return o
>                 else:
>                     return dict(score=o, feedback=f"This trajectory got a score of {o}.")
file: `docs/docs/diving-deeper/gepa-in-depth.md`
> Examples scoring at `perfect_score` (default `1.0`) drop out of the reflective minibatch. The reflection LM then sees only failures, which is what you want — proposals informed by perfect runs would suggest changes to working behavior.

### 8. instance: GEPA samples parents from the per-example Pareto frontier for exploration but returns the highest-aggregate candidate; a strong reflection LM proposes, a cheap task LM evaluates, and reflection cost can dominate (~12-36 reflection calls on medium). (unmeasured)
file: `docs/docs/diving-deeper/gepa-in-depth.md`
> When picking the next program to mutate, it samples stochastically from the per-example Pareto frontier — programs that score best on at least one example. When returning a winner from `.compile()`, it picks the single program with the highest aggregate score. The frontier is for exploration; the aggregate is for selection.
file: `docs/docs/diving-deeper/gepa-in-depth.md`
> A `medium` budget on a 2-predictor / 100-example task means ~12 mutations, each spawning 1–3 reflection calls depending on minibatch size and number of components — so ~12–36 calls to `reflection_lm`. With `gpt-4o` reflecting and `gpt-4o-mini` running the program, reflection often costs more than evaluation.

### 9. technique: Before traces reach GEPA's reflection LM, each tool result longer than 500 characters is cut to 500 with a marker stating how many characters were removed; thoughts, tool names and arguments are kept.
file: `dspy/teleprompt/gepa/instruction_proposal.py`
> _COMPACTED_CHARS = 500
file: `dspy/teleprompt/gepa/instruction_proposal.py`
>     """Return a copy of `history` with every tool result longer than `max_chars` cut to that length.
>
>     Only the `value` of each `ToolCallResult` attached to a `ToolCalls` message value is shortened; a cut
>     value ends with a marker naming how many characters were removed. Thoughts, tool names, tool
>     arguments, user inputs, and error flags are untouched.

### 10. technique: On context-window overflow, ReAct drops the oldest complete thought/tool/args/observation group and retries, up to 3 attempts, then raises.
file: `dspy/predict/react.py`
>         for key in keys[:4]:
>             trajectory.pop(key)
file: `dspy/predict/react.py`
>             message="The context window was exceeded even after 3 attempts to truncate the trajectory."

### 11. technique: ReActV2 adds a turn_budget input to every LM call ("Turn 3 of 10 (7 more after this one).") and a forced final call telling the model to submit now.
file: `dspy/predict/react_v2.py`
>         after = "this is your last turn" if remaining == 0 else f"{remaining} more after this one"
>         return {_TURN_BUDGET_FIELD: f"Turn {turn} of {max_iters} ({after})."}
file: `docs/docs/diving-deeper/react.md`
> ReActV2 always tells the model how many turns it has. Every LM call contains a `turn_budget` input that details the current turn and how many turns remain before the model must submit. Its value reads, for example, `Turn 3 of 10 (7 more after this one).`.

### 12. idea: Replay agent history as append-only user/assistant/tool messages rather than reformatting one growing trajectory field each turn, so the earlier turns stay a stable, cacheable prompt prefix.
file: `docs/docs/diving-deeper/react.md`
> Structured history makes each completed turn an append-only message group. On the next request, the system instructions and all earlier user/assistant/tool messages remain a stable prefix; only the newest result and request are appended.
file: `docs/docs/diving-deeper/react.md`
> ReAct resends the growing trajectory as one newly formatted input on each iteration.

### 13. technique: Refine retries a module and, after a below-threshold reward, has an LM assign blame per module and write concrete advice, injected into the next attempt as a "hint_" input field.
file: `dspy/predict/refine.py`
>     In the discussion, assign blame to each module that contributed to the final reward being below the threshold, if
>     any. Then, prescribe concrete advice of how the module should act on its future input when we retry the process, if
file: `dspy/predict/refine.py`
>                                 inputs["hint_"] = advice.get(signature2name.get(signature), "N/A")  # noqa: B023
>                                 signature = signature.append(
>                                     "hint_", InputField(desc="A hint to the module from an earlier run")

### 14. technique: ChatAdapter catches a parse error on its field-marker format and re-runs the same request through JSONAdapter (on by default, configurable).
file: `dspy/adapters/chat_adapter.py`
>             use_json_adapter_fallback: Whether to try JSONAdapter after an AdapterParseError.
file: `docs/docs/diving-deeper/adapters.md`
> The first time the LM produces malformed `[[ ## ## ]]` output, ChatAdapter catches the parse error and re-runs the request through JSONAdapter.

### 15. instance: Flex makes a module's whole source code the optimized parameter; GEPA's code proposer rewrites it from whole-program failures, and candidates that fail to parse or crash score as failures rather than stopping the search. (unmeasured)
file: `docs/docs/diving-deeper/flex.md`
> A `Flex`'s tunable surface is a whole `dspy.Module` subclass, held as a source string and exposed as `module_src`.
file: `docs/docs/diving-deeper/flex.md`
> A candidate that doesn't parse raises when GEPA binds it to build the program for evaluation; `Flex` optimization catches that, logs it, and scores the whole batch at the failure score, letting the search continue and simply not select the broken candidate.

### 16. finding: GEPA (auto="light") lifted gpt-5.4-nano on a multi-check haiku metric from 78.1% to 90.1%, using gpt-5.4 as reflection LM; unoptimized gpt-5.4 scored 82.4%.
file: `docs/docs/getting-started/gepa-optimization.md`
> Running this optimizer with `gpt-5.4-nano` and using `gpt-5.4` as our reflection LM, we saw our score climb from 78.1% to 90.1% against our full haiku metric. Compare this to baseline score of `gpt-5.4`, 82.4%.
file: `docs/docs/getting-started/gepa-optimization.md`
> The `auto` argument sets our budget. `auto="light"` evaluates around six candidate prompts before stopping. `"medium"` and `"heavy"` options go further, and our GEPA deep dive covers additional levers we can set.
limits: one tutorial run; no seeds, trials or dataset size stated; metric is the authors' own spaCy-based haiku checker (linked gist), not a standard benchmark.

### 17. idea: In reflective prompt search, put most data in the trainset and keep the valset the smallest representative sample: every candidate is scored on it, so a large valset buys fewer candidates per budget; omitting it lets prompts overfit.
file: `docs/docs/getting-started/gepa-optimization.md`
> There is no universal split ratio. For generalization, keep as much data as
> possible in `trainset` and make `valset` the smallest sample that still
> represents the downstream distribution. Every candidate is scored on the
> validation examples, so an unnecessarily large `valset` also reduces how many
> candidate prompts GEPA can explore within a fixed metric-call budget.
file: `docs/docs/getting-started/gepa-optimization.md`
> If you omit `valset`, GEPA reuses `trainset` for selection. That can be useful
> for inference-time search, where the goal is to find the best output for the
> examples at hand, but it deliberately allows prompts to overfit those examples.

### 18. technique: SIMBA samples several trajectories per example, picks examples with the largest best-to-worst score gap, and has an LM contrast the better and worse trajectory to write per-module "if input X, do Y" advice appended to instructions.
file: `dspy/teleprompt/simba.py`
>             # STEP 3: Sort the training buckets by (max-to-min gap, max score, and max-to-avg gap).
file: `dspy/teleprompt/simba_utils.py`
>     The module won't see its own history. It will rely on your advice balancing being concrete and being generalizable.
file: `dspy/teleprompt/simba_utils.py`
>             instructions = predictor.signature.instructions + "\n\n" + advice[name]
>             predictor.signature = predictor.signature.with_instructions(instructions)
file: `docs/docs/diving-deeper/choosing-an-optimizer.md`
> Mini-batch SGD-flavored search. Each step samples a `bsize` minibatch, finds the worst-scoring examples, and uses `prompt_model` to propose either a natural-language rule (instruction patch) or a new demo to address them.
Note: the doc says SIMBA targets the worst-scoring examples; the code ranks examples by score variability across samples (max-to-min gap), which is where a contrast pair exists.

### 19. technique: AvatarOptimizer splits training inputs into positive and negative by metric, has an LM contrast them with the actions taken, then rewrites the tool-use instruction from that feedback, capped at 3 paragraphs and keeping prior guidelines.
file: `dspy/teleprompt/avatar_optimizer.py`
> (1) Firstly, identify and contrast the patterns of inputs that have achieved good results with those that have not.
> (2) Then, review the computational logic for any inconsistencies in the previous actions.
> (3) Lastly, specify the modification in tools used that can lead to improved performance on the negative inputs."""
file: `dspy/teleprompt/avatar_optimizer.py`
> Make sure that the new instruction talks about how to use the tools effectively and should be no more than 3 paragraphs long. The previous instruction contains general guidelines that you must retain in the new instruction."""

### 20. technique: To resample an LM call despite a response cache, a rollout_id is put into the cache key (and stripped before the provider call) while temperature is forced to 1.0; a warning fires if rollout_id is used at temperature 0.
file: `dspy/clients/execution.py`
>                "model_type": lm.model_type, "rollout_id": self.rollout_id,
file: `dspy/clients/lm.py`
>             rollout_id: Optional integer used to differentiate cache entries for otherwise
>                 identical requests. Different values bypass DSPy's caches while still caching
>                 future calls with the same inputs and rollout ID. Note that `rollout_id`
>                 only affects generation when `temperature` is non-zero. This argument is
>                 stripped before sending requests to the provider.
file: `dspy/teleprompt/simba_utils.py`
>     models.extend([lm.copy(rollout_id=r, temperature=1.0) for r in rollout_ids[start_rollout_idx:]])

### 21. technique: When bootstrapping demos from a teacher's successful traces, the example being run is first removed from the teacher's own demos, so it cannot pass by copying its answer from context; demos are restored after.
file: `dspy/teleprompt/bootstrap.py`
>                     for name, predictor in teacher.named_predictors():
>                         predictor_cache[name] = predictor.demos
>                         predictor.demos = [x for x in predictor.demos if x != example]
file: `docs/docs/diving-deeper/bootstrap-fewshot-family.md`
> Right before running the teacher on example `e`, the optimizer strips `e` from every predictor’s demo list. Without this, the teacher could “succeed” by retrieving `e`‘s answer from its own demos.

### 22. technique: Random search over demo sets always includes three pinned baselines as candidates (zero-shot, labeled-only, unshuffled bootstrap), so the optimizer can return "no optimization" when that wins on the valset.
file: `dspy/teleprompt/random_search.py`
>             if seed == -3:
>                 # zero-shot
>                 program = student.reset_copy()
>
>             elif seed == -2:
>                 # labels only
file: `docs/docs/diving-deeper/bootstrap-fewshot-family.md`
> Three of the N seeds are pinned baselines (zero-shot, labeled-only, unshuffled bootstrap); the rest are randomized.

### 23. technique: Built-in LLM-judge metrics return a continuous F1 at evaluation time but a pass/fail (score >= 0.66 by default) when an optimizer passes a trace, so one judge serves both reporting and search.
file: `dspy/evaluate/auto_evaluation.py`
>         return Prediction(score=score if trace is None else score >= self.threshold)
file: `dspy/evaluate/auto_evaluation.py`
>     def __init__(self, threshold=0.66, decompositional=False):
file: `docs/docs/diving-deeper/metrics-and-evaluation.md`
> The pattern: at eval time you want a continuous score; at optimization time you want a clean pass/fail signal the search can chase.

### 24. idea: A non-deterministic metric (an LM judge, random retrieval) poisons any optimizer that filters traces by it: the kept demos reflect metric noise as much as program quality; prefer deterministic metrics or average over candidates with a held-out valset.
file: `docs/docs/diving-deeper/bootstrap-fewshot-family.md`
> Every variant above the baseline depends on the metric to filter traces. If the metric is non-deterministic (calls an LM, depends on retrieval randomness), bootstrap discovers whichever traces happened to pass on that particular run. The demos you end up with are a function of metric noise as much as program quality.

### 25. idea: Few-shot demos learned on a small trainset tend to overfit to it, while instruction rewrites tend to transfer; with a small or skewed eval set, lean toward instruction optimization (stated as a default, not a law).
file: `docs/docs/diving-deeper/choosing-an-optimizer.md`
> A demo set learned on 50 training examples describes that specific trainset. Inputs that don’t resemble those examples may not benefit. An instruction rewrite, by contrast, captures patterns at a level above the examples and tends to transfer. Not a universal law, but a useful default: if your evaluation set is small or skewed, lean toward instruction optimization.

### 26. instance: CodeAct gives tools to the model as Python source injected into the sandbox, so it calls them in code rather than as JSON tool calls; only plain functions are accepted. (unmeasured)
file: `dspy/predict/code_act.py`
>                 interpreter.execute(inspect.getsource(tool.func))
file: `docs/docs/diving-deeper/built-in-module-variants.md`
> Tools are passed as plain `def` functions and dropped into the sandbox via `inspect.getsource`, so the LM calls them as regular Python rather than as JSON-shaped tool calls.

### 27. instance: A release-notes agent skill gates drafting on the maintainer's highlights, defines inclusion by Git reachability, treats PR titles as an index rather than evidence, and bans unsupported claims such as a subprocess being a sandbox. (unmeasured)
file: `.agents/skills/writing-release-notes/SKILL.md`
> Use information already supplied rather than asking again. If highlights are missing, **wait for the maintainer's answer before drafting**.
file: `.agents/skills/writing-release-notes/SKILL.md`
> Git reachability, not merge date or PR search results alone, determines inclusion.
file: `.agents/skills/writing-release-notes/SKILL.md`
> Read the highlighted PR bodies and relevant implementation, tests, and documentation at the target revision. Use PR titles as an index, not as sufficient evidence for behavioral claims.
file: `.agents/skills/writing-release-notes/SKILL.md`
> Do not imply async means parallel, a subprocess means a security sandbox, or a backend replacement means all legacy integrations are removed.

### 28. instance: DSPy's optimizer guide says most teams start prompt-only and fine-tune only when that plateaus. It says fine-tuning's marginal lift over GEPA or MIPROv2 is usually small and sometimes negative, at much larger cost, and calls it the last lever (unmeasured)
file: `docs/docs/diving-deeper/choosing-an-optimizer.md`
> ### 8. Most teams start prompt-only and graduate to finetune only when prompt-only plateaus
>
> Prompt-only optimization costs LM tokens. Finetune costs LM tokens plus training compute plus deployment of new weights. The marginal lift of finetune over GEPA or MIPROv2 is usually small and sometimes negative, while the marginal cost is much larger. Treat finetune as the last lever, not the first.
decision: improving-the-harness/2 (supports): Backs preferring scaffold (prompt) edits, with a cost reason rather than the credit-traceability reason the Default gives.

### 29. instance: DSPy's guide names two conditions for switching to weights. Fine-tune optimizers need a tunable model, so closed providers are prompt-only. Its cheat sheet routes to fine-tuning only when prompt-only has plateaued and the model is tunable (unmeasured)
file: `docs/docs/diving-deeper/choosing-an-optimizer.md`
> ### 6. Prompt-only optimizers work with any LM; finetune optimizers need a tunable model
>
> BootstrapFewShot, COPRO, MIPROv2, GEPA, and most others mutate prompts and demos — the LM stays untouched, so closed-source providers are fair game. `BootstrapFinetune` writes new model weights and requires an LM that exposes a fine-tuning API (a local trainer, an open-source model, or a provider like OpenAI’s fine-tuning endpoint). The split decides which optimizers are even available to you.
file: `docs/docs/diving-deeper/choosing-an-optimizer.md`
> | Prompt-only has plateaued; the model is tunable | `BootstrapFinetune` |
> | You want to combine prompt + weight tuning | `BetterTogether` |
decision: improving-the-harness/2 (condition): The decision says when to switch to weights is not in the store. This gives two conditions: a plateau and model access.

### 30. technique: DSPy's BetterTogether alternates prompt and weight optimization in a set sequence such as 'p -> w -> p'. The guide advises it only after prompt-only and weight-only have both been tried
file: `docs/docs/diving-deeper/choosing-an-optimizer.md`
> **`dspy.BetterTogether(metric, **optimizers)`**
> A meta-optimizer that runs a sequence specified as a string like `"p -> w -> p"` — prompt optimization, then weight tuning, then prompt optimization again. The `optimizers` kwargs map letters to optimizer instances (`p=GEPA(...)`, `w=BootstrapFinetune(...)`). Defaults to `BootstrapRS` for `p` and `BootstrapFinetune` for `w`. Reach for it when prompt-only and weight-only have both been tried and you suspect they compose.
decision: improving-the-harness/2 (mechanism): Treats scaffold and weights as composable stages rather than either/or, with each stage separable, so credit stays traceable per stage.
