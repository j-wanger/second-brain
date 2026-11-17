---
repo: stanfordnlp__dspy
url: https://github.com/stanfordnlp/dspy
commit: c8176a8fa65e9772d9d44a33f464f4271c97b806
studied: 2026-11-16
files_read: [README.md, docs/docs/getting-started/program-dont-prompt.md, docs/docs/diving-deeper/rlm.md, docs/docs/diving-deeper/gepa-in-depth.md, docs/docs/diving-deeper/react.md, docs/docs/diving-deeper/adapters.md, docs/docs/diving-deeper/flex.md, docs/docs/learn/optimization/optimizers.md, docs/docs/api/optimizers/GEPA/overview.md, docs/docs/tutorials/output_refinement/best-of-n-and-refine.md, tests/reliability/README.md, dspy/predict/rlm.py, dspy/primitives/repl_types.py, dspy/predict/react.py, dspy/predict/react_v2.py, dspy/predict/refine.py, dspy/adapters/chat_adapter.py, dspy/teleprompt/gepa/gepa.py, dspy/teleprompt/gepa/instruction_proposal.py]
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
limits: described as "an informal run similar to this" on DSPy 2.5.29; single run, no seeds or variance reported; metric answer_exact_match.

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
