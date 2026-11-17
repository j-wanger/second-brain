---
repo: microsoft__SWE-bench-Live
url: https://github.com/microsoft/SWE-bench-Live
commit: 091279261203b243386adf256b2b107656013dbf
studied: 2026-11-16
files_read: [README.md, Development.md, evaluation/README.md, evaluation/validation.py, evaluation/evaluation.py, curation/llm_filter/verify.py, curation/swe_task_crawling/fetch_pulls.py, assets/dataset.md]
---
A continuously updated SWE-bench-style benchmark for coding agents (Python, multi-language and Windows splits), with the evaluation harness and the automated task-curation pipeline; the RepoLaunch environment-building agent is a git submodule not present in this checkout.

## Items

### 1. finding: Building environments once per repo and checking out other commits from that image (reusing extracted commands and parsers) gave >=98% success with 82% LM API cost and 78% Docker storage savings over 856 issues from 93 repos
file: `Development.md`
> This command only selects one commit for each repo to launch. After RepoLaunch completes that commit, other commits of the same repo in the dataset is git-checked out from the built image, and the RepoLaunch extracted commands and parsers are re-used. Only when direct checkout failed will the failed instances be launched by RepoLaunch. With GPT-5.6-Sol-Medium, this method achieves >=98% success with 82% savings on LM API cost and 78% savings on Docker image storage space when creating execution environments for 856 GitHub issues from 93 repos.
limits: one model (GPT-5.6-Sol-Medium); single reported run on 856 issues / 93 repos; baseline for the savings not described in this repo; the code (launch/scripts/adjacent_commit_run) is in the RepoLaunch submodule, absent here.

### 2. technique: Contamination control by time: only issues closed by a PR on or after a cutoff date become tasks, and new verified tasks are added monthly while lite and verified splits stay frozen for comparability
file: `curation/swe_task_crawling/fetch_pulls.py`
>                 if closed_at >= cutoff_date:
>                     instance = {
>                         "repo": f"{owner}/{repo_name}",
>                         "pull_number": pull_number,
>                         "issue_number": issue_number,
>                     }
file: `README.md`
> **Each month, we will add 50 newly verified, high-quality issues to the dataset test split**. The `lite` and `verified` splits will remain frozen, ensuring fair leaderboard comparisons and keeping evaluation costs manageable.

### 3. technique: Flaky-test filtering in task validation: the gold patch is applied and tests run 3 times in fresh containers; a test counts as passing only if it passed all 3, and tasks need at least one FAIL_TO_PASS test
file: `evaluation/validation.py`
>     # 3 validation for stable states
>     for check in range(3):
file: `evaluation/validation.py`
>         if 'fail' in all_status:
>             post_patch_status[test] = 'fail'
>         elif 'skip' in all_status:
>             post_patch_status[test] = 'skip'
>         else:
>             post_patch_status[test] = 'pass'
file: `evaluation/validation.py`
>     filtered_res = [i for i in results if len(i["FAIL_TO_PASS"]) > 0]

### 4. technique: LLM-judge task-quality filter (vague statement, tests demand unstated requirements, answer leaked) biased toward keeping: the prompt says output 4 if unsure and up to 3 calls keep the task if any answers 4
file: `curation/llm_filter/verify.py`
>     Your answer should be only one category number: 1,2,3 or 4. Be cautious to output 1,2,3 because it would delete this task. These tasks are expensive to create, so be tolerant and always output 4 if you are not sure.
file: `curation/llm_filter/verify.py`
>         for i in range(3):
>             response = self.llm.invoke([
>                 SystemMessage("You are an expert software engineer."),
>                 HumanMessage(prompt),
>             ]).content
>             if "4" in response:

### 5. instance: Agent-eval protocol: the agent sees only the problem statement and the container, no instance-specific prompt content, no future commits or oracle lookups, and submissions must include raw trajectories (at least 10 samples) for compliance audit (unmeasured)
file: `evaluation/README.md`
> 1. During a rollout, the agent may access only the `problem_statement` field of the Hugging Face dataset and the docker image of the task instance. It must not access any other fields, such as `hint`, `FAIL_TO_PASS`, or `test_patch`. The `test_patch` must not be applied to the repository before or during the rollout. The agent must perform a single rollout based solely on the `problem_statement` on the docker container started from the image of the task instance.
file: `evaluation/README.md`
> If your organization's policies prohibit sharing the complete set of trajectories, you must provide **at least 10** representative samples for verification.

### 6. instance: Docker does not give reproducible test outcomes across machines, so users are told to re-run the gold patch three times locally and report success over the still-valid subset as denominator (unmeasured)
file: `evaluation/README.md`
> Though we have run tests 3 times during task creation to filter out unstable instances, tests may become invalid overtime, and users have reported that different tests may fail on different machines -- docker does not guarantee full isolation. For benchmarking and training we suggest running evaluation with gold patch three times to filter invalid instances. We allow success rate report with the dorminator the actual number of instances passed with gold patch on your machine at your experiment time.

### 7. technique: Resolution scoring requires all FAIL_TO_PASS tests to pass and zero PASS_TO_PASS regressions
file: `evaluation/evaluation.py`
>     if (len(report["PASS_TO_PASS"]["failure"]) == 0) \
>         and (len(report["FAIL_TO_PASS"]["failure"]) == 0) \
>         and f2p:
>         report["resolved"] = True
