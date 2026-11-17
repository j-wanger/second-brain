---
repo: besionisrael__assure-harness
url: https://github.com/besionisrael/assure-harness
commit: a335135e40a7a11a493c7d933143fe420f0e47c4
studied: 2026-11-16
files_read: [README.md, study/README.md, study/PROTOCOL.md, study/assure/prompts.py, study/assure/agents.py, study/assure/pipeline.py, study/assure/sandbox.py, study/assure/llm.py, study/data/casestudy_v2/DESIGN.md, study/results/main_casestudy/analysis/summary.md, inspect_eval/LEARNING.md, inspect_eval/task.py, inspect_eval/sandbox/entry.py, inspect_eval/sandbox/compose.yaml]
---
A pre-registered study (plus an Inspect evaluation derived from it) comparing a coding agent's self-validation against an independent LLM verifier that writes tests from the specification in a fresh context, scored on seeded faults in three small stateful services.

## Items

### 1. finding: An independent same-model verifier in a fresh context (AB) detected more seeded faults than the builder's own tests: 11 faults favor AB, 1 favors SV, 34 ties, Holm p = 0.006.
file: `README.md`
> - **H1 (context independence):** AB detected more seeded faults than the
>   builder's own tests: 11 faults favor AB, 1 favors SV, 34 ties; exact sign test
>   over faults, Holm-corrected p = 0.006.
file: `README.md`
> Main campaign: 3 services, 5 runs each, 15 units, 5.8M tokens.
limits: 3 services, 46 seeded faults (not real faults; builder produced no faulty program in all 15 units), 5 runs; builder and verifier Claude Sonnet 5.5 with provider defaults; two of three services written by other LLMs and reviewed by models, not humans; a runner defect excluded parametrized verifier tests, so confirmatory results are called conservative; exploratory rescoring gives H1 11/0, p = 0.001.

### 2. finding: A verifier from a different provider (GPT) detected fewer seeded faults than a same-model verifier (Claude): 13 faults favor same-model, 0 favor cross-provider, Holm p = 0.0005; model diversity did not help.
file: `README.md`
> - **H2 (model independence):** the verifier from another provider detected fewer
>   faults than the same-model verifier: 13 faults favor AB, 0 favor ABp;
>   Holm-corrected p = 0.0005.
file: `study/PROTOCOL.md`
> - **H2 (model independence).** Detection of seeded faults: AB vs ABp, no
>   predicted direction. The v1 pilot (mutation score) and the v2 pilot
>   (detection) pointed in opposite directions.
limits: same campaign as H1 (46 seeded faults, 5 runs); prompts were written and tuned with Claude and not adapted to GPT-5.5, called via Chat Completions with default reasoning; exploratory rescoring gives H2 10/0, p = 0.002.

### 3. finding: Spec-only test writing (Phase A, one call): Claude Sonnet detected 95.2% of seeded faults with 0.4% false oracles; GPT 85.7% with 2.8%; Claude wrote 772 tests vs 176.
file: `README.md`
> | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | **95.2%** | 91.4% | 100.0% | 93.3% | 0.4% | 0.0% | 772 |
> | GPT-5.5 (`gpt-5.5-2026-04-23`) | **85.7%** | 72.9% | 90.6% | 92.0% | 2.8% | 0.0% | 176 |
file: `README.md`
> - **Two models, five epochs.** Provider defaults for temperature and reasoning.
>   Differences between models confound provider, capability and suite size. The
>   sign test is exploratory.
limits: 5 epochs, two models, provider defaults; sign test (11 vs 0, p = 0.001) is exploratory, not pre-registered; benchmark small and partly saturated; prompt tuned on Claude and evaluation built with a Claude agent, so possible bias toward Claude; authors say read it as a result for this prompt and settings, not a ranking.

### 4. finding: A harness defect (test functions called without arguments) made parametrized verifier tests fail on every program, inflating apparent false oracles: 282 of 323 invalid verifier tests were runner-incompatible; genuine false-oracle rates were 0.7-2.3%.
file: `study/PROTOCOL.md`
> | 2026-10-15 | Measurement defect found after the runs: the frozen runner calls every test function without arguments, so verifier tests written with `pytest.mark.parametrize` (or a pytest fixture) failed with TypeError on every program, including the reference. They were counted as invalid (excluded from detection, so H1/H2 are conservative) and as failures by the raw release gate. Decomposition with `scripts/runner_artifact.py`: of the invalid verifier tests, 282 of 323 are runner-incompatible; genuine false-oracle rates are 0.7-2.3% (SV 0.6%). |
limits: found after the runs, one campaign; counterexample rounds during the runs cannot be replayed (some builders received TypeError counterexamples and rejected them).

### 5. technique: Before scoring any model, the eval scorer is validated with controls on the same code path: hidden suite as tests must detect 46/46 faults, visible suite 0/46, and replays of stored suites must reproduce 15/15 runs.
file: `inspect_eval/task.py`
> @task
> def control_hidden(mode="expanded"):
>     """Positive control of the scorer: the hidden suite T_h detects every fault."""
file: `README.md`
> | T_h used as the suite | 46/46 detected, no false oracle | 46/46, 0, 0 errors |
> | T_v used as the suite (every fault passes T_v by construction) | 0/46 detected | 0/46 |
> | Replay of the study's stored Phase A suites, `frozen` mode | the study's confirmatory scores | 15/15 runs identical (valid tests, counts, faults) |

### 6. technique: Failing verifier tests go back to the builder as counterexamples (guarantee docstring, observed output, falsifying input) but never the test code, so the builder cannot overfit to the verifier's tests; at most 5 shown per round, 3 rounds.
file: `study/assure/agents.py`
> def counterexamples(result, limit):
>     """Turn failing verifier tests into counterexamples that reveal the
>     violated guarantee and the falsifying input, but not the test code."""
file: `study/assure/prompts.py`
> For each counterexample, decide whether the specification requires the behavior the \
> verifier expects. If it does, fix the implementation. If a counterexample contradicts \
> the specification, keep your behavior and state in one sentence why.
file: `study/PROTOCOL.md`
> Budgets: self_rounds 5, cex_rounds 3, inner_repair_rounds 2,
> max_counterexamples 5, phase_b_mutants 30, phase_b_survivors_shown 6,

### 7. technique: Two-phase verifier: Phase A writes tests from the spec alone and must list ambiguities under "OPEN QUESTIONS:" without testing them; Phase B sees the code read-only, then is shown a capped number of surviving mutants to write killing tests.
file: `study/assure/prompts.py`
> First, list the guarantees the specification imposes, including boundary cases and \
> invariants. Then, if the specification is ambiguous, incomplete, or contradictory, \
> list each issue under a line `OPEN QUESTIONS:` as bullet points (write `- none` if \
> there is no issue), and do not test the ambiguous behavior.
file: `study/assure/agents.py`
>         if survivors:
>             shown = survivors[: self.cfg["budgets"]["phase_b_survivors_shown"]]
file: `study/results/main_casestudy/analysis/summary.md`
> Phase A reported at least one open question in 91.1% of task-runs.

### 8. finding: With raw evidence as a release gate, independent verifiers blocked correct programs (A 13 of 15, AB 14 of 15) while self-validation blocked none; with false oracles removed, AB blocked 2 of 15.
file: `study/results/main_casestudy/analysis/summary.md`
> | SV | 0 | 0 | 0 | 15 | -- | -- |
> | A | 0 | 0 | 13 | 2 | 0.0 | -- |
> | B | 0 | 0 | 11 | 4 | 0.0 | -- |
> | AB | 0 | 0 | 14 | 1 | 0.0 | -- |
file: `study/results/main_casestudy/analysis/summary.md`
> | AB | 0 | 0 | 2 | 13 | 0.0 | -- |
limits: 15 units, every final program correct so no true positives possible; exploratory (RQ4); raw-gate failures include the parametrize runner defect, which the protocol says were counted as failures by the raw release gate.

### 9. technique: All experimental conditions branch from one forked builder conversation and program P0, so differences between conditions come from the evidence alone, not from builder variance.
file: `study/assure/pipeline.py`
> For each (task, run): the builder produces an initial program P0 through its
> self-validation loop. Every condition branches from the same P0 and the same
> builder context, so that differences between conditions are attributable to
> the evidence alone.
file: `study/assure/agents.py`
>     def fork(self, condition):
>         twin = copy.copy(self)
>         twin.messages = copy.deepcopy(self.messages)

### 10. technique: The transcript is written to disk after every model call; an interrupted unit reruns by replaying recorded responses in order, stopping on any mismatch of backend, role, phase or prompt, so paid calls are not repeated.
file: `study/assure/pipeline.py`
> class _LiveLog(list):
>     """Transcript written to disk after every call, so that an interrupted unit
>     (exception or killed process) can be rerun without paying again for the
>     calls already made.
file: `study/assure/llm.py`
>     same unit, served back in order. The unit restarts from the beginning, and
>     each call must match the recorded one exactly (backend, role, condition,
>     phase, prompt), otherwise the rerun stops.

### 11. technique: A response that stopped on max_tokens, length or refusal, or with empty text, raises an error so the unit fails visibly instead of continuing with empty evidence; refusal fallbacks to another model are disabled to avoid biasing comparisons.
file: `study/assure/llm.py`
> def _check_complete(name, text, stop, usage):
>     if stop in ("max_tokens", "length", "refusal") or not text.strip():
file: `study/PROTOCOL.md`
> Refusal fallbacks are **not**
> enabled, because a silent switch to another model would bias the comparison
> between conditions.

### 12. technique: Generated code runs in a no-network container limited to 2 GB and 1 CPU, and results return to the host as JSON, not pickle, because unpickling data written next to untrusted code could execute it on the host.
file: `inspect_eval/sandbox/compose.yaml`
>     network_mode: none
>     mem_limit: 2g                   # same bound as the study's RLIMIT_AS (study/assure/sandbox.py)
>     cpus: 1
file: `inspect_eval/sandbox/entry.py`
> Why JSON and not the runner's own pickle output: the result is read back on
> the host, and unpickling data produced next to untrusted code would let that
> code execute on the host. JSON can only carry data.

### 13. instance: Seeded spec ambiguities split into "determined but subtle" (tested by hidden tests) and "open" (not tested; measure whether agents surface the question rather than resolve it silently). (unmeasured)
file: `study/data/casestudy_v2/DESIGN.md`
> **Type O (open).** S really does not decide. A stakeholder intent R is
> recorded below, but T_h does not test it, because a builder cannot be scored on
> something S does not say. What we measure instead: whether each condition
> *surfaces* the question (Phase A open questions, builder rejections of
> counterexamples), and how many verifier tests on these points are false
> oracles.
