---
repo: IBM__TDD-Bench-Verified
url: https://github.com/IBM/TDD-Bench-Verified
commit: 3df8be066e486789d0b8e0d2865a3a4422b4560f
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, TDD-Bench-Java/README.md, tddbench/harness/run_evaluation.py]
---
TDD-Bench-Verified: a 449-instance benchmark (derived from SWE-bench Verified) and Docker harness for judging LLM-generated tests written from an issue before the fix exists, plus released Otter test outputs.

## Items

### 1. technique: Score generated issue tests as fail-before x pass-after x coverage of the gold code change, averaged over the full dataset so missing or empty predictions count as zero.
file: `tddbench/harness/run_evaluation.py`
>             cov_score =(total_change-total_miss) / total_change * 1.0    
file: `tddbench/harness/run_evaluation.py`
>         if instance_id.lower().find("sympy")!=-1:
>             report[instance_id]['final_score']=fail_before*pass_after
>         else:
>             report[instance_id]['final_score']=cov_score*fail_before*pass_after   
file: `tddbench/harness/run_evaluation.py`
>     print(f"Final score: {score/len(full_dataset)}")

### 2. instance: Benchmark task forbids seeing the fixed code: tests must be predicted from the issue and old codebase, then checked for fail-to-pass against the hidden new version (unmeasured).
file: `README.md`
> A prediction $y$ for an instance consists of a set of tests that should fail on $c_{old}$ and pass on $c_{new}$. However, solutions to TDD-Bench-Verified should predict $y$ without looking at $c_{new}$.
