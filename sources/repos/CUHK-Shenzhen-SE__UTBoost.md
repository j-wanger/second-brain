---
repo: CUHK-Shenzhen-SE__UTBoost
url: https://github.com/CUHK-Shenzhen-SE/UTBoost
commit: 4f32782517f23940d3ede8cd1f250667873cc0c6
studied: 2026-11-16
files_read: [readme.md, intramorphicTesting.py, UTGenerator/augtest/genTest.py, update_SWE_Bench/log_parsers.py]
---
Research toolkit (ACL 2025 paper code) that audits SWE-Bench as a coding-agent benchmark: it flags agent patches whose test results differ from the gold patch, has an LLM write extra tests for the issue, and fixes the benchmark's test-log parser. The paper's numbers are not in the repo.

## Items

### 1. idea: Passing the benchmark's human-written tests is not the same as resolving the issue; thin test suites let wrong agent patches count as resolved, so benchmark tests should be strengthened
file: `readme.md`
> UTBoost is a toolkit designed to enhance the test suites in SWE-Bench, which may lack sufficient coverage, resulting in less rigorous evaluation of coding agents. By augmenting the original test cases with additional ones, UTBoost ensures that coding agents thoroughly resolve issues, beyond merely passing human-written tests.

### 2. technique: Intramorphic testing: parse per-test statuses for the gold patch and each agent patch over the full test log; any differing test or test-name set flags the instance as suspicious for human review
file: `intramorphicTesting.py`
> if report.keys() != dict_g[sample_id].keys():
>                 print(f"Keys for {sample_id} are different between gold: {dg} and model: {dm}")
file: `intramorphicTesting.py`
> if report != dict_g[sample_id]:
>                 print(f"Report for {sample_id} is different between gold: {dg} and model: {dm}")
file: `readme.md`
> Then we can check if UTGenerator generate effective and harmless code, and then add them to SWE-Bench after confirmation.

### 3. technique: LLM test augmentation prompt gives the issue, the original test patch and its imports, asks the model to judge whether the original tests cover the issue, and samples one greedy plus N-1 completions at temperature 0.99
file: `UTGenerator/augtest/genTest.py`
> 1. You should first analyze whether the original test patch conforms to the issue. If the original test patch cannot thoroughly test the fix, generate new test cases to cover more aspects of the fix.
> 2. Feel free to add more test functions to thoroughly test the fix. Do not remove original test cases.
file: `UTGenerator/augtest/genTest.py`
> 4. You should be aware that some issues describe the incorrect behavior of the code, while some describe the correct behavior of the code. If the issue describes the incorrect behavior, please generate the test cases that expose the issue. If the issue describes the correct behavior, please generate the test cases that the correct behavior can be verified.
file: `UTGenerator/augtest/genTest.py`
> temperature=0.99,
>             # temperature=2.0,
>             batch_size=args.max_samples - 1,  # minus the 1 greedy sample

### 4. instance: Benchmark grading depends on a test-log parser, and parser defects mislabel which tests pass; the repo re-collects annotations with a refined parser (unmeasured)
file: `readme.md`
> The SWE-Bench annotation data has some labeling errors due to the defects of the original parser.
file: `readme.md`
> We think the annotations should be updated to ensure rigorous evaluation. You can find our refined parser here: `update_SWE_Bench/log_parsers.py`.
