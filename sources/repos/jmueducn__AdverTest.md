---
repo: jmueducn__AdverTest
url: https://github.com/jmueducn/AdverTest
commit: ef64ea33a9997796b459a3279b5bc72b7a375c17
studied: 2026-11-16
files_read: [README.md, generate.py, model.py, enhance_testcase.py, test.py, testIniGenPrompt.py, python_eval/enhance.py, python_eval/generate_tests.py, python_eval/prompt.py, python_eval/run_extra_rounds.py]
---
Replication package for an ISSTA 2026 paper in which two LLM agents, a test writer and a mutant generator, take turns strengthening a unit test suite (Defects4J Java and SWE-bench-style Python).

## Items

### 1. technique: Adversarial two-agent loop: Agent T writes a new test for each surviving mutant, Agent M writes new mutants on survived and uncovered lines; mutation score and coverage are recomputed after every action and fed to the next.
file: `python_eval/enhance.py`
>     For each survived mutant, ask the LLM for a new test to kill it.
>     Validates syntax, appends to test_file, verifies it passes on original code.
file: `python_eval/enhance.py`
>     Generate new mutants from THREE sources:
>       1. Survived mutant lines — lines where existing mutants survived
>          (generate harder/different mutants on those lines)
>       2. Uncovered lines — lines not touched by any mutant yet
file: `python_eval/generate_tests.py`
>         # 7. Iterative enhancement (TC → MT → TC → MT)
>         #    Java pipeline intentionally runs all 4 rounds — no early convergence.

### 2. instance: Fixed action budget instead of threshold stopping (paper uses T, M, T, M, T); but the Java orchestrator picks M when mutation score >= 70 and T otherwise, not strict alternation, so README and code differ (unmeasured).
file: `README.md`
> In the paper's main experiments, we use five enhancement actions: T, M, T, M, T. Mutation score and coverage provide feedback during the loop, rather than threshold-based early stopping.
file: `generate.py`
> ms_standard = 70
file: `generate.py`
>         if mutation_score>= ms_standard:
>             MT_ENHANCE(proj,projid,mutants_raw,mutants_tested,uncovered,llm)

### 3. technique: Each LLM-written test is accepted only if the file still parses and pytest collection succeeds (return code < 2); otherwise one repair call gets the last 1500 chars of the error, and the file is reverted if that fails.
file: `python_eval/enhance.py`
>         # Accept if returncode < 2 (0 = all pass, 1 = some fail — both OK).
>         # Only revert on returncode >= 2 (collection error / import failure).
file: `python_eval/enhance.py`
>                 f"```\n{error_output[-1500:]}\n```\n"
>                 "Please fix and return the corrected test function."

### 4. instance: Leakage control in generation prompts: agents see only source code, never the bug description, and fault detection is judged by running the generated suite on fixed and buggy versions (unmeasured).
file: `python_eval/prompt.py`
> enhance_testcase.py, and enhance_mutants.py.  All prompts give ONLY source code
> -- no bug descriptions / problem_statements.
file: `test.py`
> def bug_detection_ourgen(project,projid,fixed_dir='./defects4j_fixed',bug_dir='./defects4j_bug'):
