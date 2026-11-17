---
repo: OpenAutoCoder__Agentless
url: https://github.com/OpenAutoCoder/Agentless
commit: 5ce5888b9f149beaace393957a55ea8ee46c9f71
studied: 2026-11-16
files_read: [README.md, README_swebench.md, classification/README.md, agentless/fl/FL.py, agentless/util/compress_file.py, agentless/repair/repair.py, agentless/repair/rerank.py, agentless/util/postprocess_data.py, agentless/test/generate_reproduction_tests.py, agentless/test/select_regression_tests.py, agentless/test/run_tests.py, dev/util/cost.py]
---
A fixed, non-agentic pipeline for resolving GitHub issues (localize, repair, validate) that samples many candidate patches and picks one with tests and voting, evaluated on SWE-bench.

## Items

### 1. idea: A fixed pipeline with no agent autonomy (localize, sample repairs, validate with tests) is a strong, cheap baseline for issue-resolution tasks that agent scaffolds should be compared against.
file: `README.md`
> **Agentless** is an *agentless* approach to automatically solve software development problems. To solve each issue, **Agentless** follows a simple three phase process: localization, repair, and patch validation.

### 2. finding: Agentless solved 82 SWE-bench Lite issues (27.3%) at $0.34 average per issue; with Claude 3.5 Sonnet it reached 40.7% on Lite and 50.8% on Verified.
file: `README.md`
> **Agentless** currently is the best open-source approach on SWE-bench lite with 82 fixes (27.3%) and costing on average $0.34 per issue.
file: `README.md`
> We integrated Agentless with Claude 3.5 Sonnet to achieve 40.7% and 50.8% solve rate on SWE-bench lite and verified
limits: none stated in the repo (single reported run per setting; model for the 27.3% result not named in the README; cost computed with fixed per-token prices in dev/util/cost.py)

### 3. technique: Hierarchical localization: files, then classes/functions shown as skeletons (function bodies replaced by a placeholder, docstrings removed), then line-level edit locations sampled 4 times at temperature 0.8.
file: `agentless/util/compress_file.py`
> class CompressTransformer(cst.CSTTransformer):
>     DESCRIPTION = str = "Replaces function body with ..."
file: `README_swebench.md`
>                                 --temperature 0.8 \
>                                 --num_samples 4 \

### 4. technique: File localization merges LLM-predicted files with embedding retrieval, after the LLM first names irrelevant folders to exclude from the retrieval index.
file: `agentless/fl/FL.py`
> Please look through the following GitHub problem description and Repository structure and provide a list of folders that are irrelevant to fixing the problem.
> Note that irrelevant folders are those that do not need to be modified and are safe to ignored when trying to solve this problem.
file: `README_swebench.md`
> Finally we merge the LLM-predicted suspicious file locations with the embedding-based retrieved files to obtain a final list of relevant files:

### 5. technique: Patches are generated as SEARCH/REPLACE edits with 10 lines of context around each location; 4 location sets x 10 samples (1 greedy, 9 sampled) give 40 candidates per issue.
file: `agentless/repair/repair.py`
> Please first localize the bug based on the issue statement, and then generate *SEARCH/REPLACE* edits to fix the issue.
file: `README_swebench.md`
> These commands generate 10 samples each (1 greedy and 9 via temperature sampling) as defined `--max_samples 10`. The `--context_window` indicates the amount of code lines before and after each localized edit location we provide to the model for repair.
file: `README_swebench.md`
> The above commands will combine to generate 40 samples in total for each bug.

### 6. technique: Candidate patches are normalized (AST unparse, comments and docstrings stripped) so equivalent patches collapse, then majority vote picks among patches passing regression and reproduction tests, falling back to regression-only then all patches.
file: `agentless/util/postprocess_data.py`
>     "Remove edits to trailing spaces and comments in the patch."
file: `agentless/repair/rerank.py`
>                 if len(patch_ids) == 0:
>                     # reset to just using the all regression passing patches
file: `agentless/repair/rerank.py`
>             maj_selected_id = max(
>                 patch_ids,
>                 key=lambda i: (vote[patch_keys[i]], -first_appear_idx[patch_keys[i]]),
>             )

### 7. technique: The model writes a reproduction test that prints "Issue reproduced" / "Issue resolved" / "Other issues"; 40 samples are run on the original repo and one is chosen by majority vote to judge patches.
file: `agentless/test/generate_reproduction_tests.py`
> 3. Print "Issue reproduced" if the outcome indicates that the issue is reproduced
> 4. Print "Issue resolved" if the outcome indicates that the issue has been successfully resolved
> 5. Print "Other issues" if the outcome indicates there are other issues with the source code
file: `README_swebench.md`
> This will generate 40 samples (1 greedy + 39 temperature sampling) per issue.

### 8. technique: Regression tests come from the repo's own currently-passing tests (not the benchmark's PASS_TO_PASS), and the model removes those the fix is expected to change.
file: `agentless/test/select_regression_tests.py`
> Please identify the tests that should not be run after applying the patch to fix the issue.
> These tests should be excluded as the original functionality may change due to the patch.
file: `README_swebench.md`
> We do not use any of provided PASS_TO_PASS field in the SWE-bench benchmark

### 9. instance: Benchmark hygiene: a filtered SWE-bench Lite-S drops problems whose description contains the exact patch, misleading solutions, or too little information. (unmeasured)
file: `classification/README.md`
> Note: we filter out the problems that contain the exact patch in the problem description, misleading solutions, or do not provide enough information in the original issue description.
