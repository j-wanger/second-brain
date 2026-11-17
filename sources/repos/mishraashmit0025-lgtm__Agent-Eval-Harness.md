---
repo: mishraashmit0025-lgtm__Agent-Eval-Harness
url: https://github.com/mishraashmit0025-lgtm/Agent-Eval-Harness
commit: dd99ae95205a9cbdce0d961796bcc37428144fae
studied: 2026-11-16
files_read: [README.md, agentbench/verify.py, agentbench/metrics.py, agentbench/sandbox.py, agentbench/agents.py, agentbench/validate.py, agentbench/runner.py, tasks/customer-merge/tests/test_customers.py, tasks/access-log-latency/tests/test_report.py]
---
A small Terminal-Bench/SWE-bench-style harness for evaluating coding agents: per-trial sandboxes, hidden verifiers, task validation (oracle/nop/naive baselines) and pass@k with bootstrap confidence intervals.

## Items

### 1. idea: Most of agent-eval work is making a score mean what it says; validate tasks and isolate verifiers as first-class features
file: `README.md`
> Most of the work in agent evaluation is making sure a score means what it says. A verifier that passes an untouched repo, a task the reference solution can't solve, or a test file the agent can read or tamper with will all quietly corrupt a benchmark. So the harness treats task validation and verifier isolation as first-class features, and its own test suite attacks them.

### 2. technique: Each trial has a workspace plus a private area; the verifier and reference solution are copied in only after the agent has stopped
file: `agentbench/sandbox.py`
> Each trial gets a fresh sandbox with two areas: the workspace, which the agent
> sees and changes, and a private area outside it where the harness stages the
> reference solution and the verifier. The verifier is copied in only after the
> agent has finished, so the agent never sees the tests.
file: `agentbench/verify.py`
> def verify(task: Task, sandbox: Sandbox) -> Verdict:
>     tests_dir = f"{sandbox.private}/tests"
>     reward_file = f"{sandbox.private}/reward.txt"
>     sandbox.put(task.tests, tests_dir)

### 3. technique: Verifier runs pytest with python -I from its own dir, --confcutdir/--rootdir pinned, so agent-planted conftest.py or pytest.ini cannot fake tests
file: `agentbench/verify.py`
>         # -I keeps the workspace off sys.path and ignores PYTHON* variables; --confcutdir and running from the
>         # tests directory keep pytest from loading a conftest.py or pytest.ini the agent left in the workspace
>         cmd = (f"{q(sandbox.python)} -I -m pytest -q -p no:cacheprovider --confcutdir={q(tests_dir)} "
>                f"--rootdir={q(tests_dir)} {q(tests_dir)}")

### 4. technique: Verifiers check SHA-256 hashes of input files the agent was told not to modify, catching solutions that edit the inputs
file: `tasks/customer-merge/tests/test_customers.py`
>     for name, sha in INPUT_SHA.items():
>         assert hashlib.sha256((WS / name).read_bytes()).hexdigest() == sha, name

### 5. technique: Task validation: oracle must pass twice (flaky check), nop must score 0, verifier files must not leak into environment or instruction
file: `agentbench/validate.py`
>     if len(set(rep.oracle_rewards)) > 1:
>         rep.problems.append(f"oracle is not deterministic: rewards {rep.oracle_rewards}")
>     r = run_trial(task, NopAgent(), 0, make_sandbox)
file: `agentbench/validate.py`
>     lower = task.instruction.lower()
>     if "solve.sh" in lower or "/tests/" in lower:
>         problems.append("instruction refers to the hidden solution or tests")

### 6. technique: Unbiased pass@k as running product, with confidence intervals bootstrapped over tasks, not trials, since trials of one task correlate
file: `agentbench/metrics.py`
>     prob_all_fail = 1.0
>     for i in range(n - c + 1, n + 1):
>         prob_all_fail *= 1.0 - k / i
>     return 1.0 - prob_all_fail
file: `agentbench/metrics.py`
>     """Percentile bootstrap over tasks. Resampling tasks, not trials, because trials of one task are correlated."""

### 7. technique: Agent that outlives timeout plus 30s grace is abandoned unverified; infrastructure errors are recorded and never counted as passes or resumed as done
file: `agentbench/runner.py`
> GRACE_SECONDS = 30.0  # extra time an agent gets after its timeout before the trial is abandoned
file: `agentbench/runner.py`
>             if hung:
>                 # the agent may still be writing to the workspace, so verifying now would be meaningless
>                 rec.update(agent_timed_out=True, error="agent did not stop after its timeout")
>                 return rec
file: `agentbench/runner.py`
>     except Exception as e:  # infrastructure failure: recorded, never counted as a pass

### 8. technique: Local sandbox passes only an allowlist of env vars so API keys never reach agent commands; Docker sandbox uses no network, 2g memory, 2 CPUs, 512 pids
file: `agentbench/sandbox.py`
>     # variables a build or test needs; everything else (API keys, tokens) is dropped
file: `agentbench/sandbox.py`
>     def __init__(self, environment: Path | None = None, image: str = "agentbench-base:latest",
>                  network: bool = False, memory: str = "2g", cpus: str = "2"):
file: `agentbench/sandbox.py`
>                "--pids-limit", "512", "-w", self.workspace]

### 9. finding: Naive baselines with one realistic mistake each scored 0/1 on all 5 tasks (pass@1 0.00); oracle 3/3 on all (1.00); 15 oracle trials took 14 seconds
file: `README.md`
> | oracle (k=3) | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 | 1.00 |
> | naive baseline | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 | 0.00 |
> | nop | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 | 0.00 |
file: `README.md`
> The 15 oracle trials take 14 seconds with 5 workers on a laptop.
limits: 5 bundled tasks; one naive solution per task, one trial each; no real agent results reported.
