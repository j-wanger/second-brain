---
repo: uiuc-kang-lab__UTBoost
url: https://github.com/uiuc-kang-lab/UTBoost
commit: 1b84ea3f9374226dada712ba8d1772d31389167e
studied: 2026-11-16
files_read: [readme.md, UTGenerator/README.md, intramorphicTesting.py, UTGenerator/augtest/prompt.py, UTGenerator/augtest/genTest.py, UTGenerator/fl/FL.py, UTGenerator/util/compress_file.py]
---
Toolkit that strengthens SWE-Bench evaluation of coding agents: an LLM pipeline generates extra unit tests for each issue, and a gold-vs-agent test-result diff flags instances where agent patches pass the original tests but behave differently. The paper's numbers are not in the repo.

## Items

### 1. idea: Coding-agent benchmarks whose human-written tests under-cover the fix overcount resolved issues; augmenting the tests makes evaluation more rigorous
file: `readme.md`
> UTBoost is a toolkit designed to enhance the test suites in SWE-Bench, which may lack sufficient coverage, resulting in less rigorous evaluation of coding agents. By augmenting the original test cases with additional ones, UTBoost ensures that coding agents thoroughly resolve issues, beyond merely passing human-written tests.

### 2. technique: Intramorphic testing: parse per-test pass/fail for the gold patch and for each agent patch on the same tests; any per-test difference or test-set mismatch marks the instance suspicious for human review
file: `intramorphicTesting.py`
>             if report.keys() != dict_g[sample_id].keys():
>                 print(f"Keys for {sample_id} are different between gold: {dg} and model: {dm}")
file: `intramorphicTesting.py`
>             if report != dict_g[sample_id]:
>                 print(f"Report for {sample_id} is different between gold: {dg} and model: {dm}")
file: `readme.md`
> 2. Then we can check if UTGenerator generate effective and harmless code, and then add them to SWE-Bench after confirmation.

### 3. technique: Coarse-to-fine localization for test placement: the LLM first sees a skeleton of candidate files with function bodies stripped, picks relevant functions/classes, then sees only those regions with a line context window
file: `UTGenerator/util/compress_file.py`
>     DESCRIPTION = str = "Replaces function body with ..."
file: `UTGenerator/fl/FL.py`
>         compressed_file_contents = {
>             fn: get_skeleton(code) for fn, code in file_contents.items()
>         }
file: `UTGenerator/fl/FL.py`
>         topn_content, file_loc_intervals = construct_topn_file_context(
>             coarse_locs,
>             file_names,
>             file_contents,
>             self.structure,
>             context_window=context_window,

### 4. technique: Test-generation prompt gives the issue plus the original test patch, asks the model to judge whether that patch fully tests the fix, add tests without removing any, and emit SEARCH/REPLACE edits
file: `UTGenerator/augtest/prompt.py`
> 1. You should first analyze whether the original test patch conforms to the issue. If the original test patch cannot thoroughly test the fix, generate new test cases to cover more aspects of the fix.
> 2. Feel free to add more test functions to thoroughly test the fix. Do not remove original test cases.
file: `UTGenerator/augtest/prompt.py`
> 4. You should be aware that some issues describe the incorrect behavior of the code, while some describe the correct behavior of the code. If the issue describes the incorrect behavior, please generate the test cases that expose the issue. If the issue describes the correct behavior, please generate the test cases that the correct behavior can be verified.

### 5. instance: Benchmark labels can be wrong because of the harness's test-log parser; the authors rebuilt the parser and re-collected annotations (unmeasured)
file: `readme.md`
> The SWE-Bench annotation data has some labeling errors due to the defects of the original parser. For example: https://github.com/SWE-bench/SWE-bench/pull/314.
> We think the annotations should be updated to ensure rigorous evaluation. You can find our refined parser here: `update_SWE_Bench/log_parsers.py`.
