---
repo: eth-sri__testsuitebench
url: https://github.com/eth-sri/testsuitebench
commit: 583d2eb1ffa19f3aa0c04b7455fd13d846b4c8d9
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, docs/explore.md, scripts/README.md, scripts/agents/README.md, scripts/docker/egress-squid.conf, scripts/eval/pricing_2026-09-22.md, src/programbench/test_generation.py, src/programbench/mutants.py, src/programbench/mutation_safeguards.py, src/programbench/eval/test_suite_eval.py, docs/config.md, src/programbench/iteration_convergence.py, src/programbench/generated_suite_quality.py, src/programbench/classifier_retry.py, src/programbench/failure_attribution.py, src/programbench/spec_improvement.py, src/programbench/iteration_polish.py, src/programbench/mutant_attribution.py, src/programbench/reference_isolation.py, src/programbench/mutant_kill_validation.py, src/programbench/mutant_candidate_selection.py, src/programbench/test_spec_links.py, src/programbench/mutant_planning.py, src/programbench/skipped_tests.py, scripts/eval/summarize_agent_runs.py, scripts/eval/render_error_analysis.py, scripts/eval/check_claude_limit.py, scripts/construction/summarize_iterative_tokens.py, scripts/construction/iterate_spec.sh, ground_truth/skipped-tests/abishekvashok__cmatrix.5c082c6.json, ground_truth/skipped-mutants/abishekvashok__cmatrix.5c082c6.json]
---
A benchmark harness that asks coding-agent CLIs to write a test suite for a real CLI tool from its specification only, then scores the suite by mutation testing against agent-built mutants. The repo holds the harness and construction pipeline; the paper's measured results are not in the repo.

## Items

### 1. technique: Score agent-written tests by mutation kills, counting a mutant killed only when a test that passed on the reference binary (non-flaky across trials) fails on it
file: `src/programbench/eval/test_suite_eval.py`
> @property
>     def n_mutants_killed(self) -> int:
>         return sum(self._candidate_fails_ground_truth_passing_test(r) for r in self.candidate_results)
>
>     @property
>     def mutation_score(self) -> float | None:
>         if self.n_mutants == 0:
>             return None
>         return self.n_mutants_killed / self.n_mutants
file: `README.md`
> - **mutation score**: the fraction of mutants killed by the test suite.
> - **validity rate** the fraction of test functions that passed reference implementation.

### 2. technique: Run the reference binary twice, the second trial with a quarter of the CPU quota, so race-dependent generated tests show up as flaky and are excluded
file: `src/programbench/eval/test_suite_eval.py`
> """Run one reference trial; the second trial gets a quarter of the CPU quota.
>
>         Generated tests that race the executable (write a watched file the instant its
>         first output appears, poll with a fixed deadline) pass three identical trials by
>         luck and then read as spec contradictions. Slowing one trial widens those windows.
>         """
file: `src/programbench/eval/test_suite_eval.py`
> """Tests whose pass/fail result differs between reference trials."""

### 3. technique: Agent-generated mutants follow an immutable plan, each targeting one spec rule with a singleton kill set, with explicit anti-gaming rules against detecting the test environment
file: `src/programbench/mutants.py`
> - A valid mutant is intended to have the singleton kill set `{target_test}`. Avoid changes that affect other reference tests, unrelated crashes, global timeouts, or broad output corruption.
> - Do not detect the test environment, test name, harness process, or fixture inputs merely to force the assigned test to fail.
> - Mutate the logic that produces the behavior: do not be based on literal argument, filename, or payload strings copied from `target_test`, and do not post-process a correct result back into a wrong one. A mutant must be a rule a re-implementer could plausibly get wrong across all inputs in its class.

### 4. technique: Flag tests whose kill reach is suspiciously broad (killing more than 0.5 of all mutants) as dominant, so one crash-like test cannot carry the score
file: `src/programbench/mutation_safeguards.py`
> """Detect test functions whose mutation reach is suspiciously broad."""
file: `src/programbench/mutation_safeguards.py`
> DOMINANT_MUTANT_KILL_FRACTION = 0.5
file: `docs/explore.md`
> To let mutant validation add such tests (and tests that kill over 50% of mutants) to the skip list, pass `--prune-failing-tests`.

### 5. technique: Agent containers reach only their model API through a proxy allowlist; the agent's own web tools are disabled and evaluation runs with no network
file: `scripts/docker/egress-squid.conf`
> # Only CONNECT to 443 on the allowlisted API hosts. Everything else is denied,
> # so an agent container can reach its model API and nothing else -- no github,
> # no crates.io, no upstream source for the program it is meant to reverse
> # engineer.
file: `scripts/agents/README.md`
> - Generation has API-only egress through the internal proxy. Evaluations and
>   fresh-build verification have no network.
> - The agent's own web tools are disabled even though its provider API is
>   reachable.

### 6. instance: Cross-harness parity invariants: identical task inputs, CPU limits and evaluator flags for every agent CLI, and a complete normalized trajectory kept per phase (unmeasured)
file: `scripts/agents/README.md`
> - Every phase retains an artifact and a complete trajectory or, on conversion
>   failure, raw stdout/stderr sufficient to recover it.
> - `run_agents.sh` supplies identical task inputs, CPU limits, evaluator flags,
>   and directory layout to every configured harness.

### 7. instance: The test-generation prompt tells the agent how it will be scored, including that tests failing on the ground truth are dropped from the mutation score (unmeasured)
file: `src/programbench/test_generation.py`
> - Cover documented functional behavior thoroughly. The test suite must kill any mutants that go against the spec, while it has to pass any implementation as long as it follows the spec.
> - Pay particular attention to explicitly numbered or sectioned requirements in the specification. Cover each documented behavior with at least one meaningful test.
> - When creating tests, please break them down into smaller, focused tests rather than writing one huge test function; tests that kill the ground truth are not used when calculating the mutation score.

### 8. technique: LLM failure-classifier verdicts are checked mechanically: the quoted failing assertion and observed output must occur in that record's traceback, and a "spec contradiction" must quote a literal spec sentence (at least 12 chars), else the verdict is demoted to unknown and re-judged
file: `src/programbench/failure_attribution.py`
> def spec_quote_is_verifiable(quote: str, spec: str) -> bool:
>     """Whether a claimed specification sentence really occurs in the specification.
>
>     A fabricated quote is the one contradiction failure mode needing no judgement to catch: the
>     verdict names a specification sentence, so the sentence is either in the spec or it is not.
file: `src/programbench/failure_attribution.py`
> MIN_VERIFIABLE_QUOTE = 12
file: `src/programbench/failure_attribution.py`
>     """Demote verdicts whose quoted evidence is not in the record or the specification.
>
>     Returns the demoted indices so that exactly those records can be judged once more.
>     """
file: `src/programbench/failure_attribution.py`
>     A verdict pasted from a neighbouring record is the batch failure mode this catches: its
>     `failing_assertion` and `candidate_observed` quote a different traceback.

### 9. technique: Before an LLM judges test failures, failures are grouped by the source locations in their tracebacks, so one broken fixture is judged once instead of counted as many independent spec faults
file: `src/programbench/failure_attribution.py`
> def root_cause_key(traceback: str) -> str:
>     """Failures aborting at the same source locations share one root cause.
>
>     A broken session fixture reaches every dependent test through identical frames, and a
>     parametrized case asserts at one line. Classifying each symptom separately spends a
>     verdict per test and lets a single judgement be counted as many independent spec faults.
>     """

### 10. technique: Malformed LLM classifier batches are split in half recursively, keeping successful cases and all attempt costs, capped at 2N-1 calls; if at least 10 records and a fraction over 0.2 broke inside the classifier, the stage is rerun rather than used
file: `src/programbench/classifier_retry.py`
>     """Split malformed batches, preserving successful cases and all attempt costs.
>
>     Children run sequentially inside the original worker slot. A failed singleton
>     terminates recovery, bounding the number of calls to at most 2 * N - 1.
>     Semantic unknown judgments do not trigger retries.
>     """
file: `src/programbench/failure_attribution.py`
> MAX_CLASSIFIER_ERROR_FRACTION = 0.2
> MAX_CLASSIFIER_ERRORS = 10
file: `src/programbench/failure_attribution.py`
>     They are indistinguishable from genuine `unknown` verdicts downstream, so a polish step would
>     silently drop the requirements they cover instead of failing.

### 11. technique: A spec-refinement agent loop feeds three evidence kinds (candidate failures on the fixed suite, generated tests failing on the reference, surviving mutants) to a polish agent that must run the reference binary for every literal it adds and may not resolve an entry by weakening a requirement
file: `src/programbench/iteration_polish.py`
> - `kind: "reference_test"`, `evidence_source: "candidate"`: a fixed reference test that a CANDIDATE implementation failed.
file: `src/programbench/iteration_polish.py`
> - `kind: "generated_test"`, `evidence_source: "reference"`: a test generated from this specification that failed on the REFERENCE executable.
file: `src/programbench/iteration_polish.py`
> - `kind: "survived_mutant"`, `evidence_source: "mutant"`: a deliberate deviation from the reference that no valid generated test detected.
file: `src/programbench/iteration_polish.py`
> - Every literal string, exit status, message or ordering you add to the specification must come from running `/workspace/executable` yourself on that invocation. Run it before editing, for every entry, and specify what you observe.
file: `src/programbench/iteration_polish.py`
> - Do not resolve an entry by weakening a requirement. Describing a behavior as optional, unspecified, non-contractual, "may vary", or "need not" is permitted only when you have run the reference executable and observed it actually vary; otherwise state the behavior it exhibits, exactly.

### 12. technique: Each refinement direction stops once an iteration measures spec faults under 5% with the metric above 10%, latching on; a direction with no evidence is never counted converged, and a task whose failures are mostly errors stops entirely
file: `src/programbench/iteration_convergence.py`
>     parser.add_argument("--threshold", type=float, default=5.0, help="Spec-fault percentage below which a direction has converged")
>     parser.add_argument("--min-metric", type=float, default=10.0, help="Accuracy or validity rate a direction must exceed before it can converge; mutation score is not guarded")
file: `src/programbench/iteration_convergence.py`
>         # A direction this iteration skipped left no summary behind. Reporting it anyway would
>         # read as a flawless direction and latch it converged on the strength of no evidence.
file: `src/programbench/iteration_convergence.py`
>     Once any direction's classified failures were mostly errors (above max_error_pct), the task as a
>     whole stops: every direction latches, since such failures carry no spec evidence worth iterating on."""

### 13. technique: An agent-generated test suite is regenerated only when a share of 0.80 or more of its tests crash inside their own code; low pass rates are kept as spec evidence, and an evaluation that never ran is reported as infrastructure failure rather than regenerated
file: `src/programbench/generated_suite_quality.py`
> A low pass rate on the reference executable is the signal the polish step wants: it says the
> specification misled the test author. A suite whose tests crash inside their own code says
> nothing about the specification, and one broken fixture can take most of a suite with it (a
> fake tool with a malformed shebang disabled 24 of 33 tests in one run). Only the second kind
> is grounds for regenerating.
file: `src/programbench/generated_suite_quality.py`
> CRASH_SHARE_LIMIT = 0.80
file: `src/programbench/generated_suite_quality.py`
> An evaluation that never ran is a third outcome and must not be confused with the second.

### 14. technique: Agent inputs are staged into a cleanroom copy that drops git history, reference-binary names, hard links to excluded binaries and symlinks leaving the tree, so the agent cannot find the program it must specify or test
file: `src/programbench/reference_isolation.py`
>     """Stage inputs before mounting, without hidden references or history.
>
>     Symlinks must remain inside the input tree and cannot alias excluded files.
>     Hard links to excluded binaries are omitted too. Explicit binary mode keeps
>     the supplied executable but still strips Git history and harness backups.
>     """

### 15. technique: Long-running classifier agents must checkpoint completed entries by atomically rewriting a result file after each group and return only the file path, so a timeout or output limit keeps partial work
file: `src/programbench/failure_attribution.py`
> Persist classifications incrementally to `classifier_result.json` in the workspace.
> After each compact group, atomically rewrite that valid JSON object with every completed entry so far.
> If time or output budget runs out, leave as many completed entries as possible.
file: `src/programbench/failure_attribution.py`
> Do not return failures inline. When finished, return only:
> {{"output_path": "classifier_result.json"}}
> Do not add markdown or other text. The checkpoint file is authoritative.

### 16. technique: Cross-harness token accounting normalizes vendor counters into uncached input, cached input and output (Claude bills cache writes as input; OpenAI-style input includes cached), and a missing trajectory is reported as a status instead of dropping the run
file: `scripts/eval/summarize_agent_runs.py`
> # Uncached input, cached input, output. Claude bills cache writes as input;
> # OpenAI-style counters include the cached part in input.
file: `scripts/eval/summarize_agent_runs.py`
> The TSV contains scalar metrics and paths to the complete JSON trajectories. A
> missing trajectory is emitted as a visible status instead of dropping the run.
