---
repo: sunnydubey1111__agent-trajectory-sentinel
url: https://github.com/sunnydubey1111/agent-trajectory-sentinel
commit: 1b3e07fee53ae13407173c3ea932adb4a43e8230
studied: 2026-11-16
files_read: [README.md, derail/intervene/repair_policy.py, derail/intervene/rollback.py, derail/monitor/grounding_verify.py, derail/verify/checks.py]
---
A research system for catching LLM agent failures while a run is still going: a cheap statistical monitor over per-step telemetry (echo-state-network CUSUM fitted on healthy runs only), deterministic checks that recompute answers from the tool results the run received, and a rollback-and-retry repair ladder, with extensive measured results and stated limits.

## Items

### 1. finding: After rolling back to a checkpoint, telling the agent which check failed (no values) recovered 45% of wrong runs vs 16% for a plain resample; supplying the recomputed finding (36%) or a "use the calculator" hint (28%) did no better, and net task success rose 52% → 73% with zero correct runs broken
file: `README.md`
> | `resample` — rollback + fresh sample | 16% | *the control* | 14.7 |
> | **`located` — + which check failed, no values** | **45%** | **p=0.0001** | 6.4 |
> | `generic` — + "re-check your work" | 36% | p=0.0093 | **5.8** |
> | `specific` — + the finding, with values | 36% | p=0.0023 | 8.1 |
> | `recompute` — + "use the calculator" | 28% | p=0.13 (n.s.) | 7.2 |
> | `adaptive` | 21% | p=0.48 (n.s.) | 10.6 |
file: `README.md`
> Net over all 120 episodes, charging each policy for any correct run it broke:
> `located` takes success **52% → 73%**, recovering 25 failures and breaking
> **zero** correct runs. Retry luck is controlled for — plain resampling alone
> recovers 16%, so only the margin above that is credited to the repair.
limits: n=55 genuinely-wrong episodes, each rate the mean of three independent repeats; one qwen2.5:7b booking agent task; the repair fires on 46% of runs, costing ~1.3 extra calls and ~3.6 s per run amortised.

### 2. technique: Repair hints are built only from the run's own check findings, with no parameter through which ground truth can reach the prompt; the `located` rung names the failing check without values, and the retry budget is fixed in advance at 2 attempts
file: `derail/intervene/rollback.py`
>     if rung == "located":
>         # Names the fault and nothing else. Measured: 26 of 55 `specific`
>         # hints contain the run's true total, because the check recomputes it
>         # from the agent's own figures; this rung removes that so the two
>         # effects can be told apart.
>         if not findings:
>             return _GENERIC_HINT
>         detail = "; ".join(f.terse for f in findings)
>         return (f"A consistency check of your run so far found: {detail}. "
>                 f"Correct that before giving the final answer.")
file: `derail/intervene/repair_policy.py`
>     `max_attempts` is 2 because the ladder's whole claim is that ONE informed
>     retry beats one bare resample; a deep retry tree would answer a different
>     question and would also let persistence stand in for repair.
file: `derail/intervene/repair_policy.py`
> Forbidden to every rung, and unreachable through any signature here: the
> injected onset, the failure class, the final verdict, `success_fn`, and any
> tool result from a step after the alarm. `success_fn` scores the repaired run
> afterwards; it never shapes the repair.

### 3. finding: Deterministic checks that recompute the answer from received tool results caught failures at a recall comparable to the statistical monitor but with 0 false positives (0/63) against the monitor's 11/63; frozen checks on 120 new episodes kept 0/64 false positives
file: `README.md`
> | failures caught, T=0.2 (served) | 60% (**96%** with coverage) | 54% |
> | false positives, T=0.2 | **0/63 = 0%** | 11/63 = 17% |
> | failures caught, T=0.9 | 65% (**96%** with coverage) | 40% |
> | false positives, T=0.9 | **0/38 = 0%** | 6/38 = 16% |
file: `README.md`
> The checks were written by inspecting failures in the serving arm, so that arm
> cannot also be their test set. A further **120 episodes at disjoint task seeds**
> were collected afterwards and scored with the checks frozen: 93% caught with
> coverage, **0/64 false positives**, arithmetic errors 36/36. A **llama3.1:8b**
> arm on the same 120 task seeds, nothing retuned: **110/110** failures caught,
> 0/10 false positives.
limits: the checks were written by inspecting the serving arm's failures (the authors say that arm cannot be their test set); one booking-style task with a computable answer; qwen2.5:7b plus a llama3.1:8b arm.

### 4. finding: Deliberate attempts to make small models invent numbers produced zero fabrications in 91 episodes; a deterministic numeric-grounding verifier caught 0.55 of the 11 fabrications in a provoked corpus with 0 false positives across 55 healthy runs, while the statistical monitor missed numeric hallucination
file: `README.md`
> The project's core goal was hallucination-onset detection, and the measurement
> reshaped the delivery. Across **91 real episodes** and three elicitation
> methods — deliberate attempts to make the model invent a figure — qwen2.5:7b
> and :3b produced **zero genuine numeric fabrications**: lacking a number, they
> abstain or mis-add rather than invent. That is good alignment, and it means
> hallucination cannot be elicited on demand.
file: `README.md`
> work, so they are not fabrications and the verifier is right to stay quiet. On
> a provoked-fabrication corpus that finally powers the class (11
> ungrounded-input fabrications in 120 episodes) it catches **0.55**. Specific,
> about half sensitive — stated as measured.
file: `README.md`
> deployable online. Measured: **0 false positives across 55 label-healthy runs**
> (0/15, 0/38, 0/2 over the three organic corpora), and it fires on none of the
file: `derail/monitor/grounding_verify.py`
> A DETERMINISTIC grounding verifier, distinct from the statistical
> behavioural monitor (which was measured to miss numeric hallucination:
> grounding channel 0/4 on real organic cases, T5). It answers one question
limits: qwen2.5:7b and :3b; 11 fabrications in the provoked corpus; numeric (monetary) claims only.

### 5. technique: Numeric grounding check: every money figure the agent asserts must trace to a tool result it received, an integer multiple, a subset-sum or a standard tax applied to them; otherwise it is flagged at the step it first appears, with no ground-truth answer needed
file: `derail/monitor/grounding_verify.py`
> at each step: does every monetary figure the agent ASSERTS trace to a tool
> result it has actually received (or a legitimate arithmetic combination of
> them)?
>
>   - It flags fabrication at the step it first appears (onset detection).
>   - It needs NO ground-truth answer — only the tool results the agent saw —
>     so it is deployable online.
file: `derail/monitor/grounding_verify.py`
>   - The SUPPORTED grounded operations are: a tool-returned value, its integer
>     multiples up to a small cap (n hotel nights), a subset-sum of tool-returned
>     values, and those with a common sales-tax rate applied. A figure derived by
>     an UNSUPPORTED operation (an arbitrary percentage, an average, a
>     non-standard tax) is outside the contract and may be flagged even though it
>     is legitimate - a known false-positive risk. The contract is deliberately
>     narrow rather than pretending to validate arbitrary arithmetic.

### 6. finding: A temporal monitor's advantage over a memoryless one grows with steps available after failure onset (+0.02 at ≤3 steps, +0.08 at 4–8, +0.25 at ≥9) over 1,765 real injected episodes from 12 corpora
file: `README.md`
> The mechanism is post-onset horizon. Over 1,765 real injected episodes from 12
> corpora the ESN's detection advantage over the memoryless distance grows with
> the number of steps available after onset: **+0.02** at ≤3 steps, **+0.08** at
> 4–8, **+0.25** at ≥9, with r = **+0.20** controlling for corpus. The law
> governs the slope, not the level: the advantage is negative on some
> deployments (`langgraph7b` in every band) and shrinks with horizon on one
> (`ollama7b`), so the per-corpus table is published beside the pooled one.
file: `README.md`
> analysis over 1,765 real injected episodes from 12 corpora, and it has **never
> been computed per seed**: the diagnosis tables carry no seed column, so no
limits: never computed per seed; negative on some deployments; the generality corpora discarded 49–55% of episodes (`langgraph` 55.4%, `real` 53.8%) against 1.7% for `real_research7b`, so breadth results rest on a more selected sample.

### 7. finding: A failure monitor fitted on one agent harness did not transfer to other orchestrators (LangGraph false-alarm rate 0.958); refitting on each deployment's own healthy runs only cut false alarms to 0.000 (LangGraph) and 0.125 (AutoGen); measured step latency varied 8.6x from host load alone
file: `README.md`
> | LangGraph | frozen, zero-shot | 0.917 | 0.958 | 0.639 |
> | LangGraph | per-deployment calibrated | 0.625 | **0.000** | **0.878** |
> | AutoGen | frozen, zero-shot | 0.696 | 0.792 | 0.576 |
> | AutoGen | per-deployment calibrated | 0.913 | 0.125 | **0.899** |
file: `README.md`
> orchestrator: 30 steps that are byte-identical in generated text,
> output-token count and action still differ **8.6x** in measured `latency_s`,
> with host load the only thing that changed. Absolute log-latency tracks the
> machine, not the agent — ablating the feature outright moves episode AUC by
limits: 24 held-out healthy episodes per framework, 24 (LangGraph) and 23 (AutoGen) injected; AutoGen's 12.5% has 95% CI 2.7–32.4% and missed the 5% budget out of sample; calibrated LangGraph detection fell from 0.917 to 0.625.

### 8. idea: Episode-level AUC (maximum score over a whole run) is an offline ranking statistic, not a detection metric, and it rises with episode length; compare monitors on length-matched episodes before claiming one is better
file: `README.md`
> **The two kinds of number in this table are not interchangeable.** Detection,
> steps saved and false-alarm rate are *causal*: they come from an alarm raised
> at a step, using only what was observable by then. AUC is `episode_auc`, the
> offline ranking of an episode's maximum score against the healthy population —
> it needs the whole episode, so it cannot be earned online, and it rises with
> episode length because a longer episode gives its maximum more chances to
> exceed a healthy one. Here that inflation is large: matching healthy and
> injected episodes on length takes the ESN's 0.890 on `sim` down to 0.751
file: `README.md`
> - **delta-Mahalanobis' edge over the ESN is an artifact of length.** Raw, it
>   leads by 0.006 at every one of five seeds; length-matched, the ESN leads by
>   0.027 at every one of five. The reversal is systematic, not seed noise, and
