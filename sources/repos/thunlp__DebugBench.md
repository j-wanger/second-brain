---
repo: thunlp__DebugBench
url: https://github.com/thunlp/DebugBench
commit: 2761bab93c4c65351b19d0ef4a94b26abe47a185
studied: 2026-11-16
files_read: [README.md, evaluation/debug.py, evaluation/debug_with_traceback.py, evaluation/n_sample.py, evaluation/debugger/prompt.py, evaluation/debugger/IO_debugger.py, dataset_construction/generate_singles.py, dataset_construction/generate_multiples.py, dataset_construction/clean_comments.py, dataset_construction/src/bug_generator.py, dataset_construction/src/bug_info.py, leetcode_data/validated/validate.py]
---
DebugBench is a benchmark of LLM debugging: GPT-4 implants bugs into LeetCode solutions that pass the online judge, and models are scored by whether their fix passes the judge again. The repo holds the construction pipeline, prompts and model outputs, but not the paper's result tables.

## Items

### 1. technique: Synthetic bug instances are kept only if they actually fail: each GPT-4-implanted bug is run through the LeetCode judge and discarded when it still passes.
file: `dataset_construction/generate_singles.py`
>        bug, explanation = GENERATOR.generate_bug(code=code, lang=lang, bug_type=bug_type)
>        rw, res_dict = TESTER.test(code=bug, language=lang, task_id=case['slug'])
> 
>         if not rw:
>             case['buggy_code'] = bug
>             case['explanations'] = explanation
>             res.append(case)

### 2. technique: The seed solutions are themselves filtered by the judge first, so every bug has a known-good oracle that passes the same tests used for scoring.
file: `leetcode_data/validated/validate.py`
> def is_valid(solution: dict) -> bool:
>     """ test whether the solution can pass leetcode OJ """

### 3. technique: Generated bugs are scrubbed of leaked hints: the prompt forbids comments about the bug, and a cleaner strips comments from every line that differs from the oracle.
file: `dataset_construction/src/bug_generator.py`
> You MUST NOT ADD ANY COMMENT ABOUT THE BUG IN CODE. Your reply should be like this: 
file: `dataset_construction/clean_comments.py`
>     different_lines = [line for line in generated_lines if line not in original_lines]
> 
>     # assign signs
>     assert lang in ('python3', 'cpp', 'java')
>     comment_mark = '#' if lang == 'python3' else '//'
> 
>     # modify lines
>     for line in different_lines:
>         if comment_mark in line:
>             new_line = line[: line.find(comment_mark)]
>             modified_code = modified_code.replace(line, new_line)

### 4. technique: Multi-bug instances (2, 3 or 4 bugs) are built by three-way merging independent single-bug diffs against the oracle; conflicting edits are dropped, then up to 250 per file are sampled.
file: `dataset_construction/generate_multiples.py`
>             if patch1[idx1][0] == '+' and patch2[idx2][0] == '+' and patch1[idx1] != patch2[idx2]:
>                 raise Exception("delta conflict!")
file: `dataset_construction/generate_multiples.py`
>         json.dump(random.sample(double_bugs, min(250, len(double_bugs))), f, indent=4)

### 5. technique: A traceback setting runs the buggy code first and puts its runtime error into the debugging prompt, so feedback from execution can be compared against static debugging on the same instances.
file: `evaluation/debug_with_traceback.py`
>                     old_rw, old_res_dict = tester.test(code=case['buggy_code'], language=lang, task_id=case['slug'])
>                     traceback = old_res_dict.get('runtime_error', None)
>                     fixed_code, fixing_exp = debugger.debug(lang=lang, code=case['buggy_code'], traceback=traceback)
file: `evaluation/debugger/IO_debugger.py`
>             user_prompt = code + f'\nTraceback\n{traceback}'

### 6. instance: Contamination control by release date: all instances were released after June 2022, so the benchmark postdates older training data (unmeasured).
file: `README.md`
> - All the instances were released after June 2022.
