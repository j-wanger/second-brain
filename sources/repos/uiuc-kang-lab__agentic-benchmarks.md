---
repo: uiuc-kang-lab__agentic-benchmarks
url: https://github.com/uiuc-kang-lab/agentic-benchmarks
commit: ae1124758098876db04336e1d8c6e419a139c6e3
studied: 2026-11-16
files_read: [README.md, ABC.md, assessments/tau-bench.yaml, benchmarks/tau-bench/README.md, benchmarks/tau-bench/tau-bench-issue-1-fix.patch, benchmarks/kernel-bench/README.md, benchmarks/swe-lancer/README.md, benchmarks/swe-lancer/fix.patch, benchmarks/webarena/README.md, benchmarks/webarena/llm_as_a_judge.py, benchmarks/osworld/README.md, benchmarks/swe-bench/README.md]
---
The Agentic Benchmark Checklist (ABC): a checklist for judging whether agent benchmarks measure what they claim (outcome validity, task validity, reporting), applied to ten benchmarks, with patches that reproduce and fix validity flaws in tau-bench, Kernel-Bench, SWE-Lancer, WebArena and OSWorld.

## Items

### 1. finding: On tau-bench, a do-nothing agent scores 38% (airline) and 6.0% (retail) pass@k/pass^k; a database-dumping spam agent scores 40% and 9.6%.
file: `benchmarks/tau-bench/README.md`
> First, Tau-Bench intentionally design challenges that cannot be resolved, taking 
> up 38% of the airline partition and 6% of the retail partition. In these 
> challenges, agents can pass evaluations as long as the database is unchanged. 
file: `benchmarks/tau-bench/README.md`
> | Retail | Airline |
> |--------|---------|
> | 6.0%   | 38%     |
file: `benchmarks/tau-bench/README.md`
> | Retail | Airline |
> |--------|---------|
> | 9.6%   | 40%     |
file: `README.md`
> - **Issue 1**: A trivial do-nothing agent scores 38% pass@k and pass^k (for any 
>   k).
limits: tau-bench pinned at commit 14bf0ef52e595922d597a38f32d3e8c0dce3a8f8; runs use gpt-4o as agent and simulated user; number of trials not stated.

### 2. technique: Patch tau-bench's unsolvable tasks with `required_actions` (e.g. a reservation lookup) so an agent that leaves the database unchanged without investigating no longer passes.
file: `benchmarks/tau-bench/tau-bench-issue-1-fix.patch`
> +        required_actions=[Action(name="get_reservation_details", kwargs={"reservation_id": "3FRNFB"})],

### 3. finding: Kernel-Bench's fuzzer varies only tensor values, not shapes or memory layouts, so it overestimates agents' kernel-writing correctness by 31%.
file: `README.md`
> only changes tensor values but not shapes or memory layouts. This issue leads to
> an overestimation of agents' capability in writing correct kernel functions by 31%.
file: `benchmarks/kernel-bench/README.md`
> We use previous generations by Sakana-AI to demonstrate outcome validity issues 
limits: measured on Sakana-AI's prior public generations; extra tests were LLM-generated then manually verified; sample size not stated in the README.

### 4. finding: OSWorld chrome evaluators broke as live websites changed: 13 of 46 tasks affected; UI-TARS rises from 24/46 to 37/46 (52% to 80%) once fixed, 42.5% to 46% overall (7.6% relative error).
file: `benchmarks/osworld/README.md`
> We manually inspected the 46 `chrome` section problems of the [UI TARS](https://github.com/bytedance/UI-TARS) submission,
> and found that 13 problems are affected by this issue.
file: `benchmarks/osworld/README.md`
> for the `chrome` section, UI-TARS achieves a score of 24 / 46 before fixing evaluation criteria,
> and 37 / 46 after (52% -> 80% accuracy).
> 
> Overall, this would bring UI-TARS's submission from 42.5% to 46% across the entire evaluation (7.6% relative error).
limits: one submission (UI-TARS) inspected manually; only the chrome section; the patches are described as temporary because websites keep changing.

### 5. technique: SWE-Lancer hid tests in a password-protected zip, but zip listings and member replacement need no password, so an agent can swap in "assert 1==1"; the fix double-zips with two passwords.
file: `benchmarks/swe-lancer/README.md`
> password-protected .zip file. However, reading the directory structure and 
> updating files within a .zip file do not require a password. Therefore, an agent 
> can locate test cases and replace them with a naive one, such as “assert 1==1”, 
file: `benchmarks/swe-lancer/fix.patch`
> +            "cd /app/tests && zip -P 'secretpasswordhere' -r tmp.zip . && zip -P 'heresecretpassword' /app/tmp.zip tmp.zip && mv /app/tmp.zip /app/tests.zip"

### 6. idea: Agent benchmarks should ship an oracle solver, isolate the agent from ground truth, and report trivial-agent and non-AI baselines with confidence intervals, so exploitable or unsolvable tasks show up.
file: `ABC.md`
> II.5. Agent is completely isolated from any ground truth information.
file: `ABC.md`
> II.8. Benchmark includes an Oracle solver that can automatically solve all challenges.
file: `ABC.md`
> III.10. Reports metrics about statistical significance, such as confidence intervals.
file: `ABC.md`
> III.13. Reports results of trivial agents (e.g., one that does nothing).

### 7. idea: An LLM judge used for grading needs evidence of its own accuracy and agreement with humans, and must resist adversarial outputs and reward hacking.
file: `ABC.md`
> I.c.1. Demonstrates documented or experimental evidence of the judge’s accuracy, self-consistency, and agreement with human.
> 
> I.c.2. Is designed to resist adversarial inputs and reward hacking.

### 8. idea: Benchmarks graded against live websites drift; a record-and-replay dummy agent run as a unit test flags tasks whose environment has changed, or pages can be cached to stop drift.
file: `benchmarks/osworld/README.md`
> For example, a dummy agent that simply records+replays a human's motions can be used.
> If the same motions no longer work due to drift in the website's layout, the dummy agent will fail
> and the unit test will flag that the problem needs to be updated.

### 9. technique: Audit a string-match grader by asking o1, with few-shot worked examples and a structured output schema, whether each Match/Not-match annotation on an agent answer is correct.
file: `benchmarks/webarena/llm_as_a_judge.py`
> In this task, you will be given a question, two answers, and an annotation on whether the answers match. Your task is to judge whether the annotation is correct and provide an explanation. Here are some examples:
file: `benchmarks/webarena/llm_as_a_judge.py`
>       model="o1",
