---
repo: eth-sri__testsuitebench
url: https://github.com/eth-sri/testsuitebench
commit: 583d2eb1ffa19f3aa0c04b7455fd13d846b4c8d9
studied: 2026-11-16
files_read: [README.md, docs/explore.md, scripts/README.md, scripts/agents/README.md, scripts/docker/egress-squid.conf, scripts/eval/pricing_2026-09-22.md, src/programbench/test_generation.py, src/programbench/mutants.py, src/programbench/mutation_safeguards.py, src/programbench/eval/test_suite_eval.py]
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
