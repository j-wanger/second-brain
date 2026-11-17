---
repo: theoxo__self-repair
url: https://github.com/theoxo/self-repair
commit: fcda7a193a732d89fc1f610074c719682228fbc4
studied: 2026-11-16
files_read: [README.md, src/humaneval/repair.py, src/humaneval/explain.py, src/humaneval/models/OAIModel.py, src/humaneval/models/repair_user.txt, src/humaneval/models/repair_assistant.txt, src/humaneval/models/joint_explanation_user.txt, src/humaneval/models/joint_explanation_assistant.txt, src/humaneval/models/explanation_assistant.txt, src/apps/repair.py, paper/analysis/sample-and-estimate.py, paper/Makefile, paper/data/apps/run-analysis.sh, paper/data/apps/processed/gpt4-full-kn-batch.json]
---
Code and analysis scripts for the ICLR 2024 paper "Is Self-Repair a Silver Bullet for Code Generation?": LLMs generate programs, get test-failure feedback, explain the bug and repair it, on HumanEval and APPS. The result data and processed numbers are Git LFS pointers or tarballs in this clone, so no measured results are readable here.

## Items

### 1. technique: Split self-repair into a feedback step and a repair step; the feedback model is told to explain the bug in text and write no code, so a different (stronger) model can supply feedback to the repairer.
file: `src/humaneval/models/OAIModel.py`
>                 "content": "You are a helpful programming assistant. You are helping a user write a program to solve a problem. The user has written some code, but it has some errors and is not passing the tests. You will help the user by giving a detailed but concise textual explanation of what is wrong with the code. You will *not* generate any code, because the user wants to fix the code themselves.",
file: `README.md`
>     - `repairs`: if the completion passed, `null`. Otherwise, a list of items much like the completions, except also equipped with an `explanation` field (which, in the case of modelX+modelY results, is generated separately by modelX). Note that for repairs, `tokens_generated` counts both the program and the explanation (all text preceding it).

### 2. technique: The repair prompt concatenates the spec, the failing code, the actual test error message from execution, and the textual explanation, after a one-shot worked example.
file: `src/humaneval/repair.py`
>     instruction = f"The code does not pass the test cases. The error encountered was: `{result['result']}`"
file: `src/humaneval/models/OAIModel.py`
>                         "### QUESTION",
>                         spec,
>                         "### INCORRECT CODE",
>                         self.open_delim,
>                         incorrect_code,
>                         self.close_delim,
>                         error_message,
>                         explanation,

### 3. technique: Judge repair at equal compute: bootstrap pass rate and tokens generated over a grid of initial samples np and repairs per failure nfr (1000 resamples, seed 2023), against a no-repair baseline over a range of sample counts.
file: `paper/analysis/sample-and-estimate.py`
>     parser.add_argument('--np', required=False, nargs="+", type=int, default=[1, 2, 5, 10, 25])
>     parser.add_argument('--nfr', required=False, nargs="+", type=int, default=[1, 3, 5, 10])
>     parser.add_argument('--seed', required=False, type=int, default=2023)
file: `paper/analysis/sample-and-estimate.py`
>     parser.add_argument('--num-samples', required=False, type=int, default=1000, help='The number of samples to use for each np, nfr')
file: `paper/analysis/sample-and-estimate.py`
>     params = [] if args.no_baseline else [(i, 0) for i in range(1, 51)]
>     params.extend([(np, nfr) for np in args.np for nfr in args.nfr])

### 4. technique: Cost accounting stops at the first passing candidate in sequential mode (depth-first: repair one base program before sampling the next), so tokens reflect what an early-exit agent would spend.
file: `paper/analysis/sample-and-estimate.py`
>                 if args.mode == 'sequential-dfs':
>                     # if we're doing dfs, we want to sample the first base program first
file: `paper/analysis/sample-and-estimate.py`
>                         tokens_generated += bp['tokens_generated']
>                         samples_drawn += 1
>                         if bp['binary'] or bp['fault'] == 'passed':
>                             num_passed += 1
>                             break
