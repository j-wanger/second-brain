---
repo: rabbit0v0__Beyond-Coverage-and-Mutation-A-Blind-Spot-Analysis-of-LLM-Generated-Unit-Tests
url: https://github.com/rabbit0v0/Beyond-Coverage-and-Mutation-A-Blind-Spot-Analysis-of-LLM-Generated-Unit-Tests
commit: ab90ce896c162bcce9ccc677b6019a8dee05f974
studied: 2026-11-16
files_read: [README.md, docs/reproduction.md, docs/custom_assertion_mutation_operator_table.md, analysis/final-mixed-runs/release/README.md, analysis/final-mixed-runs/release/inventory.json, prompts/java_zero_shot_plain_main.txt, prompts/java_intention_planning_plan.txt, prompts/java_intention_planning_generate.txt, prompts/java_mutation_feedback_generate.txt, prompts/java_compile_repair.txt, scripts/run_java_sota_pipelines.py, scripts/run_java_pilot.py]
---
Research code for judging LLM-generated Java unit tests beyond coverage and mutation score: generation pipelines (zero-shot, intention planning, mutation feedback, Panta) plus an evaluator that scores boundary-value adequacy, control-flow adequacy and oracle strength. The repo ships derived profiles but states no headline numbers in text.

## Items

### 1. technique: Plan-then-generate: one call returns a JSON list of test intentions (category, inputs, expected, assertion, rationale), a second call writes the test file from that plan.
file: `scripts/run_java_sota_pipelines.py`
>         raw_plan, plan_usage = client.call(
>             system="You design precise, concise Java unit-test intentions. Return only JSON.",
>             prompt=plan_prompt,
>         )
>         intention_plan = extract_json_object(raw_plan)
>         generation_prompt = build_generation_prompt(task, source_code, intention_plan)
>         raw_generation, generation_usage = client.call(
>             system="You generate concise, executable Java tests. Return only Java code.",
>             prompt=generation_prompt,
>         )
file: `prompts/java_intention_planning_plan.txt`
> - `category`: one of `normal`, `boundary`, `exception`, `branch`, `state`,
>   `collection_domain`, `interaction_dependency`, `oracle_strength`.

### 2. technique: Compact verifier feedback before it reaches the model: only SURVIVED or NO_COVERAGE mutants are kept, capped at 20 by default, grouped by behavior category with at most 3 examples each, plus a truncated flag and a repair instruction.
file: `scripts/run_java_sota_pipelines.py`
>     interesting = [
>         item
>         for item in details
>         if item.get("status") in {"SURVIVED", "NO_COVERAGE"}
>     ]
file: `scripts/run_java_sota_pipelines.py`
>         group = groups.setdefault(category, {"count": 0, "examples": []})
>         group["count"] += 1
>         if len(group["examples"]) < 3:
>             group["examples"].append(entry)
file: `scripts/run_java_sota_pipelines.py`
>         "repair_instruction": "Generate targeted assertions/inputs for the grouped surviving or uncovered mutants; do not merely repeat calls.",
>         "truncated": len(interesting) > len(compact),
file: `scripts/run_java_sota_pipelines.py`
>     parser.add_argument("--max-feedback-mutants", type=int, default=20)

### 3. technique: One-shot compile repair: if the generated test fails to compile or run, the model gets one repair call with the tail of the build logs, cut to the last 12000 characters, and the result is rechecked.
file: `scripts/run_java_sota_pipelines.py`
> def read_failure_log(workdir: Path, prompt_name: str, max_chars: int = 12000) -> str:
file: `scripts/run_java_sota_pipelines.py`
>             chunks.append(f"## {path.name}\n{text[-max_chars:]}")
>     return "\n\n".join(chunks)[-max_chars:]
file: `prompts/java_compile_repair.txt`
> - Preserve meaningful tests and assertions when possible.
> - If an intended behavior is unobservable due to private-only state, replace it
>   with the strongest legal black-box assertion available.
> - Do not weaken the suite into smoke tests unless there is genuinely no
>   observable behavior.

### 4. technique: Score generated tests by oracle kills, not any failure: a mutant caught by an assertion scores 1.0, one that only crashes the test with an uncaught exception scores 0.0 and stays in the denominator.
file: `docs/custom_assertion_mutation_operator_table.md`
> | Kill classification | A recognized assertion or verification failure is `killed_by_oracle`. An uncaught non-assertion exception or a process crash is `killed_incidentally`. The collector reads exception-type headers and crash evidence rather than diagnostic-message keywords or test-source dataflow. If failure evidence is insufficient, the outcome is `coverage_unverified`. |
file: `docs/custom_assertion_mutation_operator_table.md`
> generated variants and then averages those obligation scores. Under this policy,
> `killed_by_oracle` scores `1.0`, while `survived` and `killed_incidentally` score
> `0.0` by default. However, `--incidental-score exclude` removes incidental kills
file: `docs/custom_assertion_mutation_operator_table.md`
> Incidental kills remain in the default denominator even though they do not earn
> OS credit. Missing or unclassifiable failure evidence is excluded rather than
> guessed.

### 5. instance: Failed generated tests are kept out of adequacy averages rather than scored zero, and execution/failure counts are reported separately as a funnel (unmeasured).
file: `README.md`
> The report also includes an **Execution Funnel** counting compilation and
> execution successes, and **Failure Classification** grouping unsuccessful runs
> by failure type and stage using the recorded logs. For this passing example,
> expect one compilation success, one execution success, and zero failed runs.
> Failed runs are excluded from adequacy averages, not scored as zero.
