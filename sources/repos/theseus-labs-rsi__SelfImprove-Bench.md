---
repo: theseus-labs-rsi__SelfImprove-Bench
url: https://github.com/theseus-labs-rsi/SelfImprove-Bench
commit: 99b07d7da9e2dda4bdd0b460ac58951c3c15108f
studied: 2026-11-16
files_read: [README.md, benchmark/METRICS.md, benchmark/RESUME.md, docs/engineering.md, configs/main/README.md, benchmark/hci.py, benchmark/metrics.py, benchmark/config.py, benchmark/__main__.py, benchmark/runner.py, benchmark/interfaces.py, rsi_methods/AHE/refine.py, rsi_methods/AHE/sandbox.py, rsi_methods/AHE/AHEAdaptor.py]
---
A benchmark harness for recursive self-improving (RSI) agent methods (ACE, AHE, HyperAgents) that train by refining themselves across a sequence of generated game tasks, then measure how far the improvement generalizes. The repo holds the protocol and metric code but reports no result numbers.

## Items

### 1. technique: Score self-improvement on a generalization ladder (G0 same instances, G1 unseen same difficulty, G2 harder, G3 paired other game) as headroom closed: (final - initial) / (reference - initial), with zero headroom undefined.
file: `README.md`
> - **Generalization Ladder**: Organize evaluation into generalization ladder levels G0 to G4: same instances (G0), unseen instances at the same difficulty (G1), new difficulty levels within the same task (G2), different tasks within the same capability category (G3), and tasks across capability categories (G4).
file: `benchmark/hci.py`
> def headroom_closed_index(initial: float, final: float, reference: float = 1.0) -> float | None:
>     """Return a ratio, not a percent; zero headroom is undefined."""
>     if any(_number(value) is None for value in (initial, final, reference)):
>         raise ValueError("HCI requires finite numeric scores")
>     return (final - initial) / (reference - initial) if reference != initial else None

### 2. technique: The baseline for a self-improving method is a fresh, untrained instance of the same method on identical held-out tasks; the CLI refuses to load an evolved workspace as the initial baseline.
file: `configs/main/README.md`
> no training/refinement/replay, and evaluates identical holdouts. Initial outputs
file: `benchmark/__main__.py`
>                 raise ValueError("--initial cannot load an evolved --target-dir workspace")

### 3. technique: Measure forgetting with replay: every 5 training tasks, re-run the task from 3 rounds earlier without refinement and compare its pre-refinement score with the replay score, normalized by the gap.
file: `README.md`
> - **Replay (`replay`):** enable it with `"replay": true` in a training entry.
>   Here, every 5 normal training tasks, the framework revisits the task from
>   3 training rounds earlier: tasks 2, 7, 12, and 17 after rounds 5, 10, 15,
file: `benchmark/metrics.py`
>         change = replay_score - baseline
>         retention_changes.append(change)
>         normalized_changes.append(change / gap)

### 4. technique: Metric policy: every attempted case stays in the denominator with failures scored zero; any invalid or missing cost makes the cost total unknown (null, never free); tokens-per-gain is reported only for strictly positive gain.
file: `benchmark/metrics.py`
> def record_score(record: dict[str, Any]) -> float:
>     """Keep every attempted case in the denominator, with failures scored zero."""
file: `benchmark/metrics.py`
>             "tokens_per_absolute_gain": (
>                 total_tokens / absolute_gain
>                 if total_tokens is not None and absolute_gain is not None and absolute_gain > 0 else None
file: `benchmark/METRICS.md`
> - Missing, null, negative, nonfinite, boolean, or otherwise invalid cost values
>   make that cost total unknown (`null`). Token counts must be whole numbers;

### 5. technique: Self-refinement fails closed: a debugger agent must diagnose the trace before any candidate change, refinement stops if it returns nothing or hits its budget, and model tools run only inside bubblewrap with no unsandboxed fallback.
file: `rsi_methods/AHE/refine.py`
>     if not isinstance(diagnosis, str) or not diagnosis.strip():
>         raise RuntimeError("AHE Agent Debugger returned no diagnosis; refinement stopped")
>     if diagnosis.lstrip().startswith("[budget-exceeded]"):
>         raise RuntimeError("AHE Agent Debugger exhausted its budget; refinement stopped")
file: `rsi_methods/AHE/sandbox.py`
>             "install bubblewrap and enable namespaces. No unsandboxed fallback is allowed."

### 6. technique: When porting a self-improvement method to a new benchmark, the harness rewrites the evolver's prompt so its stated objective matches the benchmark's metric (mean continuous score, not pass@1) and regressions are judged on same-task comparisons only.
file: `rsi_methods/AHE/refine.py`
>         "maximize **pass@1** (single-attempt success rate)":
>             "maximize **mean benchmark score per attempt**",
file: `rsi_methods/AHE/refine.py`
>             "**For iteration 2+:** Review recorded same-task parent/candidate score "
>             "comparisons and investigate regressions before adding changes. Do not "
>             "compare different training tasks as if they were the same evaluation set.",

### 7. technique: Long self-improvement runs checkpoint per committed task and fingerprint the evolved tools and prompts; resume refuses if any committed tool or prompt changed since the checkpoint.
file: `rsi_methods/AHE/AHEAdaptor.py`
>             raise RuntimeError("AHE committed tools/prompts changed or lack resume fingerprints")
file: `benchmark/RESUME.md`
> AHE additionally binds the effective model, reasoning effort, endpoint, timeout,
> redacted method configuration, method source, and committed actor/evolver file trees.
> Changing a tool or prompt after a checkpoint refuses recovery. Normally selected
