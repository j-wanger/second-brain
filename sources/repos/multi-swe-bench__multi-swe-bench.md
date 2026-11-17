---
repo: multi-swe-bench__multi-swe-bench
url: https://github.com/multi-swe-bench/multi-swe-bench
commit: 24f493f8a103e72312ded4f6b9c89f081d69cb09
studied: 2026-11-16
files_read: [README.md, docs/build-dataset-quick-start.md, docs/contribution-demo.md, docs/manual-verification/annotation-results/README.md, multi_swe_bench/harness/report.py, multi_swe_bench/harness/gen_report.py, multi_swe_bench/harness/constant.py, multi_swe_bench/collect/filter_prs.py]
---
Multi-SWE-bench is ByteDance Seed's multilingual issue-resolution benchmark for coding agents (SWE-bench style), with the Docker harness that builds instances and scores submitted patches.

## Items

### 1. technique: each instance runs tests three times (base, base+test patch, base+test+fix patch) and is valid only if fix stage has results, no pass-to-fail regressions, at least one test flips to pass, and no anomalous pattern
file: `multi_swe_bench/harness/report.py`
> "  run  : Execute the test command without any patches applied.\n"
> "  test : Execute the test command after applying the test patch.\n"
> "  fix  : Execute the test command after applying both the test patch and the fix patch.\n"
file: `multi_swe_bench/harness/report.py`
> # 2. No new failures
> for name, test in self._tests.items():
> if test.test == TestStatus.PASS and test.fix == TestStatus.FAIL:
file: `multi_swe_bench/harness/report.py`
> # 3. Fix something

### 2. technique: a submitted patch counts as resolved only if every test the gold patch moved into p2p, f2p, s2p (skip-to-pass) or n2p (absent-to-pass) lands in the same bucket under the candidate patch
file: `multi_swe_bench/harness/gen_report.py`
> for p2p in dataset.p2p_tests:
> if p2p not in report.p2p_tests:
file: `multi_swe_bench/harness/gen_report.py`
> for n2p in dataset.n2p_tests:
> if n2p not in report.n2p_tests:
file: `multi_swe_bench/harness/report.py`
> resolved_ids = [report.id for report in reports]

### 3. instance: benchmark tasks are mined from merged PRs linked to issues by closing keywords, then human-verified following the SWE-bench Verified annotation approach; 1,632 instances kept from 2,456 candidates by 68 annotators (unmeasured)
file: `README.md`
> spans ​7 languages (i.e., Java, TypeScript, JavaScript, Go, Rust, C, and C++) with ​1,632 high-quality instances, curated from 2,456 candidates by ​68 expert annotators for reliability.
file: `docs/manual-verification/annotation-results/README.md`
> Our manual annotation process was inspired by and references the approach of SWE-Bench-Verified taken by OpenAI.
file: `multi_swe_bench/collect/filter_prs.py`
> keywords = {

### 4. instance: smaller curated subsets (400-instance mini, 300-instance flash) are released to cut evaluation compute and speed agent rollouts (unmeasured)
file: `README.md`
> This collection features 300 carefully selected multilingual evaluation instances, designed for rapid evaluation and efficient agent rollouts.
file: `README.md`
> 400 instances in total, covering 8 languages, designed to reduce compute cost and make evaluation faster and easier.

### 5. instance: a `hints` field describing newly defined variables in the test and fix patches was added to all instances to make tasks fully specified, since hidden tests may reference names the issue never mentions (unmeasured)
file: `README.md`
> We have added a `hints` field to all instances in Multi-SWE-bench, describing the newly defined variables in `test.patch` and `fix.patch`, making the tasks more complete.
