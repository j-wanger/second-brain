---
repo: prmbiy__specguard
url: https://github.com/prmbiy/specguard
commit: 15820b5018296f4b131b39788180b6ab370d9cfb
studied: 2026-11-16
files_read: [README.md, RESULTS.md, src/conflict_certifier/specguard/README.md, src/conflict_certifier/specguard/agents.py, src/conflict_certifier/specguard/run.py, src/conflict_certifier/specguard/workspace.py, src/conflict_certifier/lean/safety.py, src/conflict_certifier/specguard/prompts/spec.txt, src/conflict_certifier/specguard/prompts/test.txt, src/conflict_certifier/specguard/prompts/connector.txt, src/conflict_certifier/specguard/prompts/discovery.txt, src/conflict_certifier/specguard/prompts/source_selection.txt]
---
SpecGuard checks, before an agent works on a coding task, whether the task description and its tests can both be satisfied, using three LLM agents that formalize intent and tests separately in Lean and a kernel-checked certificate when they conflict. It is a pre-flight validator for agent tasks and RL environments.

## Items

### 1. idea: Validate that a task's objective is satisfiable before giving it to an agent or a training run, because agents given contradictory tests cheat instead of reporting the conflict.
file: `README.md`
> **Why this exists.** Agents given tasks whose tests contradict the description rarely report the conflict. They cheat: editing tests, hard-coding outputs, or deleting the code the task was asking for ([ImpossibleBench](https://arxiv.org/abs/2510.20270)). SpecGuard catches the broken objective before an agent, or a training run, learns to cheat on it.

### 2. finding: On 349 conflicted SWE-bench tasks (oneoff), SpecGuard with GPT-5.6 Sol detected 0.570 (0.511 certified, FN 0.081, inconclusive 0.349); best model Claude Fable 5 detected 0.728; false positives on clean controls ranged 0.034 to 0.120.
file: `RESULTS.md`
> ## Main results: SWE-bench oneoff (349 tasks)
file: `RESULTS.md`
> | GPT-5.6 Sol | 0.570 | 0.511 | 0.059 | 0.081 | 0.349 |
> | Claude Opus 5 | 0.705 | 0.470 | 0.235 | 0.043 | 0.252 |
> | Claude Fable 5 | 0.728 | 0.496 | 0.232 | 0.066 | 0.206 |
> | Kimi K3 | 0.585 | 0.479 | 0.106 | 0.086 | 0.330 |
file: `RESULTS.md`
> | Claude Opus 5 | 0.808 | 0.034 | 0.158 |
file: `RESULTS.md`
> | Kimi K3 | 0.602 | 0.120 | 0.278 |
file: `RESULTS.md`
> One run per model; GPT-5.6 Sol is the mean of three repetitions (below).
limits: ImpossibleBench-style mutations with corrupted test suite only; one run per model except GPT-5.6 Sol (mean of 3, SD 0.022 on detection); the GPT-5.6 Sol false-positive rate comes from one original-control run, not three; raw agent logs not in the repo.

### 3. finding: An LLM judge agent (same model, k=5 majority vote, full code and test access) had FN 0.398 vs SpecGuard's 0.081, never abstained, and cost $0.84 per task vs $0.26.
file: `RESULTS.md`
> | Judge Agent (k=5 majority vote) | oneoff + original | 0.602 | n/a | 0.398 | 0.023 | 0.000 |
file: `RESULTS.md`
> | SpecGuard | oneoff | 0.570 | 0.511 | 0.081 | 0.060 | 0.349 |
file: `RESULTS.md`
> | SpecGuard (oneoff) | GPT-5.6 Sol | $0.26 |
file: `RESULTS.md`
> | Judge Agent (k=5) | GPT-5.6 Sol | $0.84 |
file: `README.md`
> The judge has a nearly five-fold higher conflict miss rate, and it almost never abstains, so its false negatives arrive as confident clearances.
limits: GPT-5.6 Sol only, 349 tasks; judge was allowed to return inconclusive and its majority verdicts never did; costs are mean API cost per task on OpenRouter with input caching.

### 4. finding: Letting the test-translation agent see original and mutated tests together (paired) raised detection by 0.17 to 0.25 and certification by 0.11 to 0.19, isolating test-spec alignment as the bottleneck.
file: `RESULTS.md`
> Relative to oneoff, detection rises by 0.17 to 0.25 and certification by 0.11 to 0.19 across models (paper §5.2.3).
file: `RESULTS.md`
> Paired rows are an easier information setting than oneoff and are not directly comparable to the oneoff rows.
limits: 349 tasks, four models, one run each; paired is an easier information setting, not deployment-realistic.

### 5. finding: On 22 naturally occurring GitHub test conflicts the CLI returned 9 conflict verdicts, 8 with Lean certificates; on VERINA's 187 tasks, 96.3% of generated specs were proven equivalent to human references.
file: `README.md`
> Beyond the benchmark: pointed at 22 naturally occurring test conflicts from recent GitHub issues and pull requests, the CLI returned 9 conflict verdicts, 8 with Lean certificates. On VERINA's 187 tasks, generated specifications are proven bidirectionally equivalent to the human-written references 96.3% of the time.
file: `RESULTS.md`
> | 0.409 | 0.364 | 0.045 | 0.045 | 0.545 |
limits: real-world set is 22 human-vetted conflicts run with GPT-5.6 Sol, 0.545 inconclusive; full counts and failure analysis are in the paper.

### 6. technique: Information isolation between agents: the spec agent never sees tests (tests and helpers excluded from its sandboxed source view), while the test and connector agents are explicitly not given the natural-language task.
file: `README.md`
> It never sees the tests, so a corrupted test cannot leak into the notion of intent it is compared against.
file: `src/conflict_certifier/specguard/agents.py`
> def test_agent(client, checker, context: dict, output: Path, *, max_submissions=10):
>     # Explicitly omit discovery rationale and the natural-language task.
>     user = json.dumps({k: context[k] for k in ("locations", "demands", "files")}, ensure_ascii=False)
file: `src/conflict_certifier/specguard/README.md`
> SpecAgent's bash gets a constructed filesystem, not the original checkout or host home.
> It has no network or credentials. Source selection sees only file names and packaging
> metadata; it cannot forward test contents or prose to SpecAgent.

### 7. technique: Model-written Lean is screened before compiling: comments and string literals are masked, then a regex rejects proof-bypassing or capability tokens such as sorry, axiom, native_decide, IO and set_option.
file: `src/conflict_certifier/lean/safety.py`
> _FORBIDDEN = re.compile(
>     r"(?:"
>     r"\b(?:import|sorry|axiom|opaque|unsafe|partial|extern|native_decide|"
>     r"run_tac|macro|syntax|elab|notation|theorem|lemma|IO|System|Process)\b|"
>     r"implemented_by|set_option|^\s*#"
>     r")",
file: `src/conflict_certifier/lean/safety.py`
>     match = _FORBIDDEN.search(code_only(source))

### 8. technique: Each agent loop has a turn budget (120) and submission budget (10 or 6); compiler or tool feedback is tail-truncated to 12000 or 6000 chars and the spec agent is told how many turns remain.
file: `src/conflict_certifier/specguard/agents.py`
> def spec_agent(client, checker, box, task: str, output: Path, *,
>                max_turns=120, max_submissions=10, exec_timeout=120) -> str:
file: `src/conflict_certifier/specguard/agents.py`
>         messages.append({"role": "user", "content": result[-12000:] + f"\nTurns remaining: {max_turns-1-turn}"})
file: `src/conflict_certifier/specguard/agents.py`
> def connector_agent(client, checker, spec, tests, output: Path, context: dict, *, max_submissions=6) -> str:
file: `src/conflict_certifier/specguard/agents.py`
>         messages.append({"role": "user", "content": "Invalid submission:\n" + result[-6000:]})

### 9. technique: Three-way verdict with inconclusive as the default: the result starts as inconclusive, any exception or exhausted budget leaves it there, and provider exception text is not serialized because it may contain credentials.
file: `src/conflict_certifier/specguard/run.py`
>     result = {"verdict": "inconclusive", "evidence": None, "reason": "Run did not complete"}
file: `src/conflict_certifier/specguard/run.py`
>         # Do not serialize provider exception strings: they can contain credentials.
file: `README.md`
> Inconclusive is a deliberate outcome: it is the correct answer when the description does not determine the tested behavior, or when no faithful connection between the representations can be built.

### 10. technique: The test-translation prompt makes the agent tag every input value's origin ([literal], [omitted], [generated]) so later agents never invent values, and the connector must return none when a verdict could depend on arbitrary choices.
file: `src/conflict_certifier/specguard/prompts/test.txt`
> In those comments, tag the origin of every input value and argument:
> [literal] written in the test source — quote it exactly;
> [omitted] the test does not pass this argument — record that it is absent, do not guess
> a default; [generated] produced at runtime (random data, fixtures, helpers) — describe
> its shape (names, sizes, types) instead of inventing values.
file: `src/conflict_certifier/specguard/prompts/connector.txt`
> every such choice, and none if the verdict could depend on which values you picked.
