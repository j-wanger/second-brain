---
repo: loversky02__Agent-as-a-Router
url: https://github.com/loversky02/Agent-as-a-Router
commit: 0727dca926a1bda0a53231e62e8a31924b25b095
studied: 2026-11-16
files_read: [README.md, src/experience.py, src/policies.py, src/verifier.py, src/featurizer.py, src/sandbox.py, scripts/run_live_eval.py, scripts/run_drift.py]
---
A re-implementation of the Agent-as-a-Router paper: a learning router that picks which coding model handles each task, accumulating execution-verified per-task-dimension success statistics in a persistent store and choosing by Thompson sampling or by an LLM that reads those statistics.

## Items

### 1. finding: Giving a real LLM router (claude-haiku-4-5) retrieved per-dimension success stats cut cumulative regret from 61.3 to 28.9 (~53%) over 500 held-out tasks; the vanilla LLM router was close to random (68.8).
file: `README.md`
> Over 500 held-out tasks (real `cc/claude-haiku-4-5` brain, 0 failures):
>
> | router | cumulative regret |
> |---|---|
> | Oracle | 0.0 |
> | Thompson +stats (bandit) | 15.8 |
> | Random | 68.8 |
> | LLM router — **vanilla** | **61.3** |
> | LLM router — **+stats** | **28.9** |
>
> Per-dimension statistics cut the real LLM router's regret by **~53%**. Vanilla ≈
> random — a capable model still can't infer per-instance difficulty or per-model
> competence from the prompt alone; the stats supply exactly that missing information.
file: `scripts/run_live_eval.py`
> Phase 2 (real LLM, parallel): on a held-out test set, a REAL LLM router routes each
> task WITH those statistics (+stats) vs WITHOUT them (vanilla). Providers stay mock,
> so a ground-truth oracle lets us score cumulative regret. The independent frozen
limits: only the routing decisions are real LLM calls; the models routed to are mock simulators with ground-truth success probabilities; stats trained on a mock stream; single run with one router model; the paper reports +15.3%.

### 2. finding: In the offline mock simulation, keeping per-dimension stats cut a Thompson bandit's cumulative regret by 47.4% versus a global (vanilla) bandit (200.1 vs 380.8); authors attribute the size above the paper's +15.3% to synthetic structure.
file: `README.md`
> Bandit (global, vanilla)            67.6%       0.572     1394       380.8
> ACRouter (per-dim, +stats)          73.5%       0.605     1742       200.1   <- best learner
> Oracle (zero-regret floor)          80.2%       0.659     1918         0.0
>
> >> Task-dimension stats cut cumulative regret by +47.4% vs the vanilla router.
file: `README.md`
> compromise. (Magnitude here exceeds the paper's +15.3% because the synthetic
> environment has strong per-dimension structure; the *direction* is the point.)
limits: synthetic task stream and mock providers; the authors say only the direction, not the magnitude, should be taken from it; no trial count or seeds reported in the table.

### 3. technique: Execution-grounded routing memory: a SQLite Beta(alpha, beta) posterior per (task dimension, model), updated from verified pass/fail, with an optional decay factor that discounts old evidence so the router tracks model drift.
file: `src/experience.py`
>             self.db.execute(
>                 "UPDATE stats SET "
>                 "alpha = 1 + (alpha - 1) * ? + ?, "
>                 "beta  = 1 + (beta  - 1) * ? + ?, "
>                 "n = n + 1, sum_cost = sum_cost + ?, sum_latency = sum_latency + ? "
>                 "WHERE dimension=? AND model=?",
>                 (self.decay, s, self.decay, 1.0 - s, cost, latency, dimension, model))
file: `scripts/run_drift.py`
>     for label, decay in [("No forgetting (decay=1.0)", 1.0), ("Forgetting (decay=0.9)", 0.9)]:

### 4. technique: Cost-aware Thompson sampling over models: sample P(success) from each model's Beta posterior, score it minus lambda times cost, take the argmax; posterior variance drives exploration on cold start.
file: `src/policies.py`
>             p = self.rng.betavariate(s.alpha, s.beta)        # sample P(success)
>             score = p - self.lmbda * self.costs[m]           # cost-aware utility
file: `src/verifier.py`
>     return (1.0 if passed else 0.0) - lambda_cost * cost

### 5. technique: LLM-as-router with retrieved stats: the prompt lists each candidate's measured success rate, run count and cost for the task's dimension; the reply is parsed as JSON, falling back to the first model named, then the first arm.
file: `src/policies.py`
>                 rows.append(f"- {m}: success={s.mean_success:.0%} over {s.n} runs, "
>                             f"cost={self.costs[m]:.2f}{note}")
file: `src/policies.py`
>     if choice in models:
>         return choice, why
>     for m in models:                       # fallback: first arm named in the text
>         if m in (text or ""):
>             return m, why or "name-matched"
>     return models[0], why or "fallback"

### 6. technique: Hierarchical priors for unseen task types: the posterior for a model blends GLOBAL, task-type and exact-dimension cells with weights 0.25, 0.5, 1.0, so a new dimension inherits coarser experience instead of cold-starting.
file: `src/policies.py`
>     LEVEL_WEIGHTS = (0.25, 0.5, 1.0)   # GLOBAL, type, specific
file: `src/policies.py`
>             for k, w in zip(keys, self.LEVEL_WEIGHTS):
>                 s = self.store.get(k, m)
>                 alpha += w * (s.alpha - 1.0)
>                 beta += w * (s.beta - 1.0)

### 7. idea: The routing decision-maker should be a cheap model: the router must cost less than the models it routes to.
file: `src/policies.py`
>     A cheap model is the right choice here — the router should cost less than the
>     models it routes to.

### 8. technique: Test-based verifier: generated code plus the task's asserts run in a subprocess with a 10 s timeout, and success is a sentinel string printed only after all asserts pass; the authors state it is not a security sandbox.
file: `src/sandbox.py`
> This is NOT a security sandbox: it executes model-generated code in a subprocess
> with a timeout and a temp dir. Fine for trusted benchmarks (MBPP/HumanEval); for
> untrusted code run it inside a container/VM. Returns (passed, detail).
file: `src/sandbox.py`
> def run_tests(code: str, tests, imports=None, timeout: float = 10.0):
file: `src/sandbox.py`
>         "print('__ALL_TESTS_PASSED__')",
