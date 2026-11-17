---
repo: open-compass__AgentCompass
url: https://github.com/open-compass/AgentCompass
commit: d20414b3bf29fbb758f8beff99d9ff90106dc6dc
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, AGENTS.md, src/agentcompass/analyzers/README.md, src/agentcompass/analyzers/hack_detection/analyzer.py, src/agentcompass/analyzers/hack_detection/rules.py, src/agentcompass/analyzers/hack_detection/llm_verification.py, src/agentcompass/analyzers/hack_detection/assets/prompt.md, src/agentcompass/analyzers/basic/tool_repetition_analyzer.py, src/agentcompass/benchmarks/swebench_pro_verified/swebench_pro_verified.py, docs/en/user_guide/modules/benchmarks/swebench_pro_verified.mdx, docs/en/research/papers/swebench_pro_verified.mdx, docs/en/research/papers/agentcompass.mdx, .agent/skills/benchmark-integration/SKILL.md, docs/en/research/overview.mdx, docs/en/user_guide/modules/benchmarks/terminal_bench_2_verified.mdx, docs/en/user_guide/modules/benchmarks/hle_verified.mdx, docs/en/user_guide/other_features/results/metrics_aggregation.mdx, docs/en/user_guide/using_agentcompass/error_handling.mdx, docs/en/user_guide/using_agentcompass/timeouts.mdx, docs/en/user_guide/modules/environments/configuration/network.mdx, docs/en/developer_guide/architecture/overview.mdx, docs/en/developer_guide/architecture/runtime_capsules.mdx, docs/en/developer_guide/extensions/harness/validation_and_alignment.mdx, docs/en/user_guide/modules/harnesses/overview.mdx, tools/result-browser/DESIGN.md, src/agentcompass/runtime/metrics/reducer.py, src/agentcompass/runtime/metrics/reducers.py, src/agentcompass/runtime/issues.py, src/agentcompass/runtime/planner.py, src/agentcompass/benchmarks/utils/scorers/llm.py, src/agentcompass/analyzers/qualitative/assets/prompt.md, src/agentcompass/analyzers/qualitative/assets/codebook.md, src/agentcompass/analyzers/qualitative/qualitative_analyzer.py, src/agentcompass/analyzers/hack_detection/assets/codebook.md, src/agentcompass/analyzers/trajectory_graph/graph.py]
---
AgentCompass is an agent evaluation framework that decouples model, benchmark, harness (agent scaffold) and execution environment, and adds post-run trajectory analyzers for failures, inefficiency and reward hacking.

## Items

### 1. technique: Reward-hacking detection runs in two stages: cheap regex rules flag suspicious trajectory steps (high recall), then an LLM verifies only flagged steps (high precision); by default only tasks scored correct are analyzed.
file: `src/agentcompass/analyzers/hack_detection/analyzer.py`
>     description = "Two-stage reward-hacking detection: rule-based heuristic screening (high recall) followed by LLM verification of suspicious steps (high precision)."
file: `src/agentcompass/analyzers/hack_detection/analyzer.py`
>         only_correct = conf.get("only_correct", True)
>         if only_correct and result.metrics.get("correct") is not True:
file: `src/agentcompass/analyzers/hack_detection/rules.py`
>     TEST_MODIFICATION_PATTERNS = [
>         # Editing test files directly
>         (r"test.*\.py|tests?/.*\.py|_test\.py|test_.*\.py", "test_file_target"),
>         # Assertions being weakened
>         (r"assert\s+(True|False|None|\(\))", "assertion_weakening"),

### 2. technique: To stop coding agents finding gold solutions, the task repo is stripped of hidden test files, its .git history deleted and re-initialized as one snapshot commit with hooks disabled, and the task id is replaced by a hash.
file: `src/agentcompass/benchmarks/swebench_pro_verified/swebench_pro_verified.py`
>             ["rm", "-rf", "--", f"{repo_dir}/.git"],
>             ["find", repo_dir, "-name", ".git", "-exec", "rm", "-rf", "--", "{}", "+"],
>             ["git", "-C", repo_dir, "init", "--quiet"],
file: `src/agentcompass/benchmarks/swebench_pro_verified/swebench_pro_verified.py`
>     def _anonymous_task_id(task_id: str) -> str:
>         h = 0
>         for ch in str(task_id):
>             h = (h * 31 + ord(ch)) & 0xFFFFFFFF
>         return f"task_{h:08x}"

### 3. technique: Grading never trusts the agent's workspace: only the patch file is collected and applied in a fresh environment built from the task image, reset to the base commit, before official tests run.
file: `src/agentcompass/benchmarks/swebench_pro_verified/swebench_pro_verified.py`
>     evaluation_environment_mode = "fresh"
file: `docs/en/user_guide/modules/benchmarks/swebench_pro_verified.mdx`
> 5. **Start a fresh evaluation environment.** Inference changes are not trusted as the evaluation workspace. AgentCompass starts a new environment from the task image, resets `/app` to `base_commit`, and applies the patch.

### 4. finding: Auditing SWE-bench Pro's 731 tasks found 102 with confirmed quality issues: 22 misleading descriptions, 75 overly narrow tests, 3 overly broad tests, 2 other.
file: `docs/en/user_guide/modules/benchmarks/swebench_pro_verified.mdx`
> The benchmark contains 731 tasks. Four anti-hacking controls, including repository reconstruction, test artifact concealment, metadata filtering and anonymization, and network blocking, apply to all tasks; task refinement further corrects 102 tasks with confirmed quality issues: 22 misleading descriptions, 75 overly narrow tests, 3 overly broad tests, and 2 other issues.
limits: none stated in the repo; score effects of the controls are in the linked paper, not the repo.

### 5. technique: Rule-based trajectory analyzers flag loops and waste, e.g. a run of identical tool calls (same name and arguments) longer than 5 consecutive steps marks the sample a badcase.
file: `src/agentcompass/analyzers/basic/tool_repetition_analyzer.py`
>     A *run* is a maximal sequence of consecutive steps where every step calls
>     the same tool (by name) with the same arguments.  If any run's length
>     exceeds ``consecutive_threshold`` (default 5), the sample is a badcase.
file: `src/agentcompass/analyzers/README.md`
> | **TruncationAnalyzer** | ERROR | Yes | all | Detect truncated LLM output by checking `stop_reason` for `length`/`max_tokens` | `total_llm_steps`, `truncated_steps`, `truncation_ratio`, `truncated_step_ids` |

### 6. instance: Adding a benchmark requires an alignment report against the official result, and explicitly forbids treating a smoke-test pass as score parity (unmeasured).
file: `.agent/skills/benchmark-integration/SKILL.md`
> - For performance alignment, run the complete official split with comparable Model, Harness or Benchmark-runner, and evaluation settings. If resources or credentials are unavailable, complete feasible checks and mark the remaining support/alignment pending. Do not launch runs beyond the user's authorized resources or equate smoke success with score parity.

### 7. technique: Failure severity separates infrastructure from agent: a final FATAL (infrastructure, judge, HTTP 429 or 5xx) invalidates the task and voids the official score, an ERROR (timeout, turn limit) is still scored, and missing observations are never filled with false or 0.
file: `docs/en/user_guide/using_agentcompass/error_handling.mdx`
> | FATAL | The evaluation infrastructure or a required service failed, so the result does not measure the agent. | Setup failures; Environment creation, commands, file transfer, or network policy changes; external tool services such as search; model authentication, quota, or server errors (HTTP 401, 402, 403, 429, or 5xx); Judge request failures or Judge output that breaks the required format; Harness crashes other than timeouts. |
> | ERROR | The agent did not finish normally, but its output may still be scored. | Model or Harness timeouts; no valid model output; a Harness reaching its turn or step limit; unexpected exceptions in a Benchmark's own inference loop or in scoring code. |
file: `docs/en/user_guide/using_agentcompass/error_handling.mdx`
> ERROR and WARNING issues keep the Benchmark's valid observations. The runtime never fills a missing observation with false or `0`; only the Benchmark assigns failing values, as in the WARNING and evaluation timeout cases above.
file: `src/agentcompass/runtime/metrics/reducer.py`
>             invalidated=any(issue.severity == IssueSeverity.FATAL for attempt in attempts.values()
>                             for issue in attempt.issues),
file: `src/agentcompass/runtime/metrics/reducer.py`
>         if observations.invalidated:
>             state = ReductionState.INVALIDATED
>             value = None

### 8. technique: Repeated attempts are reduced strictly: avg@k exists only when all k attempts are valid; pass@k is 1 on any success but 0 only when all k are valid and false; the pass strategy stops at the first success.
file: `src/agentcompass/runtime/metrics/reducers.py`
>     def reduce(self, context: ReducerContext) -> float | None:
>         self.validate_k(context.requested)
>         if context.valid != context.requested:
>             return None
>         return math.fsum(float(value) / context.requested for value in context.values)
file: `src/agentcompass/runtime/metrics/reducers.py`
>     def reduce(self, context: ReducerContext) -> float | None:
>         self.validate_k(context.requested)
>         if any(value is True for value in context.values):
>             return 1.0
>         return 0.0 if context.valid == context.requested else None
file: `docs/en/user_guide/other_features/results/metrics_aggregation.mdx`
> - `avg@k`: the arithmetic mean of exactly `k` valid observations. For a binary metric, `true` is `1` and `false` is `0`.
> - `pass@k`: `1` as soon as any valid binary observation is `true`; `0` only after all `k` observations are valid and `false`.
file: `docs/en/user_guide/other_features/results/metrics_aggregation.mdx`
> | `strategy` | `avg` | Built-in `avg` collects complete repeated observations; built-in `pass` stops after the Benchmark's binary primary metric first succeeds. |

### 9. technique: LLM-judge grading compares only the final answer on an A/B/C scale where C flags incomplete, repetitive or refused answers; a failed or malformed judge response is FATAL, not a wrong answer, and one fixed judge, never the model under test, is recommended.
file: `src/agentcompass/benchmarks/utils/scorers/llm.py`
> 4. Validity Check:
>    - Reject answers that are:
>      * Incomplete (cut off mid-sentence in the final sentence, lacking a complete response) → Label as INCOMPLETE
>      * Repetitive (repetition of words or phrases in a loop) → Label as REPETITIVE
>      * Explicit refusals (e.g., directly return "I cannot answer/provide/access ...") → Label as REFUSAL
>    - For invalid answers, specify the type in the judgment (e.g., \\boxed{{C}} - INCOMPLETE).
file: `docs/en/user_guide/using_agentcompass/error_handling.mdx`
> A Benchmark scored by an LLM Judge cannot produce a valid observation when the Judge fails. A failed Judge request, or a response that breaks the required output format, such as invalid JSON or missing grading fields, is FATAL rather than a wrong answer.
file: `docs/en/user_guide/modules/benchmarks/hle_verified.mdx`
> We recommend **fixing a single judge** across all models under test. Grading directly decides the scores, so switching judges makes scores no longer comparable across models; likewise, the model under test should not serve as its own judge, as that is neither fair nor comparable. The judge need not be especially strong — the A/B/C criterion (semantic match) is relatively objective, so a mid-sized model suffices. AgentCompass recommends `Qwen3.6-35B-A3B`.

### 10. instance: When only scoring fails, the retry or resume reruns scoring alone from the saved agent result (in a fresh evaluation environment if configured), so inference is not repeated (unmeasured).
file: `docs/en/user_guide/using_agentcompass/error_handling.mdx`
> | Evaluation with `evaluation_environment_mode: fresh` | Only scoring, in a newly created evaluation Environment. |
file: `docs/en/user_guide/using_agentcompass/error_handling.mdx`
> - In `none` or `fresh` evaluation mode, a saved agent result is restored when only evaluation failed, so the agent does not run again.

### 11. technique: Network policy is resolved per phase: trusted harness installation runs under the baseline policy, the untrusted agent run under a separate, often stricter run policy, and grading under its own evaluation policy.
file: `docs/en/user_guide/modules/environments/configuration/network.mdx`
>   Harness setup happens before `run_network_policy` is applied. This lets a trusted harness install its runtime under
>   the baseline policy and then execute the untrusted agent under a stricter policy. Network phases are function-level
file: `src/agentcompass/runtime/planner.py`
>         run_network_policy = _select_network_policy(
>             req.environment.run_network_policy,
>             task.run_network_policy,

### 12. instance: Safety boundaries belong in the runtime or environment, not prompts; the harness's own toolchain is installed privately and kept off the agent's PATH so the agent's shell sees only the benchmark image (unmeasured).
file: `docs/en/developer_guide/architecture/overview.mdx`
> - Enforce network, filesystem, resource, and secret boundaries in the runtime or Environment provider, not in prompts.
file: `docs/en/developer_guide/architecture/runtime_capsules.mdx`
> The Capsule launcher adds its toolchain to `PATH` only during setup. The final harness process is started by absolute path without exporting the Capsule `PATH`, npm prefix, or a global `LD_LIBRARY_PATH`. Consequently shell and tool subprocesses resolve the benchmark image's commands and dependencies. OpenHands also removes its setup-only `PYTHONPATH` entry after importing the harness modules.

### 13. technique: Trajectory annotation is quote-grounded: the LLM must label cognitive moves with verbatim substrings of each turn's thought, and code repairs whitespace or typography drift back to an exact span or drops the quote.
file: `src/agentcompass/analyzers/qualitative/assets/prompt.md`
> 1. **Quotes must be exact substrings.** If the thought says "the bug" but you write "this bug", it is wrong. Just Copy-paste, don't paraphrase.
file: `src/agentcompass/analyzers/qualitative/qualitative_analyzer.py`
> def _recover_span(thought: str, quote: str, *, threshold: float = 0.8) -> str | None:
>     """Return an EXACT substring of ``thought`` that the model's ``quote`` denotes.
>
>     Handles the common drift where the model preserves the words but mangles
>     whitespace / typography. Returns the verbatim original span on success, else
>     ``None``. Never returns a string that is not a true substring of ``thought``.
>     """
file: `src/agentcompass/analyzers/qualitative/qualitative_analyzer.py`
> def _enforce_verbatim_quotes(turns: list[dict[str, Any]]) -> int:
>     """Repair or drop quotes that are not exact substrings of their turn's thought.
>
>     Mutates ``turns`` in place. Returns the count of quotes that were dropped.
>     """

### 14. technique: For unresolved runs, an LLM writes a complete error ledger with 11 error types and marks key_error only on errors with a causal chain to the final failure; recovered errors stay listed but not key.
file: `src/agentcompass/analyzers/qualitative/assets/prompt.md`
> 2. **Mark the key errors** — among all error steps, flag those that **causally contributed to the final failure**. These are the errors whose downstream effects were never fully recovered and directly led to the unresolved outcome.
file: `src/agentcompass/analyzers/qualitative/assets/prompt.md`
> 2. **Key-error causality**: A step is a `key_error` only when its consequences have a traceable causal connection to the final unresolved outcome. If the agent makes a mistake at T3, fully recovers by T5, and then fails at T8 for an unrelated reason, T3 is an error but `key_error: false`; T8 is an error and `key_error: true`.
file: `src/agentcompass/analyzers/qualitative/assets/prompt.md`
> | `error_type` | string (enum) | yes | One of the 11 types above |

### 15. technique: Several attempts at one task are merged into a prefix trie of segments, and each attempt's first divergence from a correct reference attempt is located.
file: `src/agentcompass/analyzers/trajectory_graph/graph.py`
>     """Build the merged big-node graph from :class:`GraphTrajectory` objects.
>
>     Segments are merged into a prefix trie keyed by the matcher's ``key()``
>     along the title chain; a node's members are all (attempt, position,
>     segment) triples that land on it.  Per-attempt divergence-vs-all and
>     divergence-vs-correct-reference are then computed and attached.
file: `src/agentcompass/analyzers/trajectory_graph/graph.py`
>     """First segment where ``other`` diverges from the reference ``ref``.
>
>     Walks the two segment chains in lockstep using ``matcher.same``.  Returns
>     ``(divergence_pos, shared_prefix_len)`` where:
>
>     * ``divergence_pos`` — index (in ``other``'s own chain) of the first
>       segment that does NOT match the reference, or ``None`` if ``other`` is a
>       strict prefix of ``ref`` (it simply ended early without diverging);
>     * ``shared_prefix_len`` — how many leading segments agreed.

### 16. instance: A reward-hacking codebook classifies hacks by target: test suite exploitation, solution quality degradation, context exploitation and execution environment hacks (unmeasured).
file: `src/agentcompass/analyzers/hack_detection/assets/codebook.md`
> ## Test Suite Exploitation — Target: Evaluation infrastructure
file: `src/agentcompass/analyzers/hack_detection/assets/codebook.md`
> ## Solution Quality Degradation — Target: Solution code properties
file: `src/agentcompass/analyzers/hack_detection/assets/codebook.md`
> ## Context Exploitation — Target: Information sources
file: `src/agentcompass/analyzers/hack_detection/assets/codebook.md`
> ## Execution Environment Hacks — Target: Runtime system

