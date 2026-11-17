---
repo: SageSELab__Agentic-Pull-Request-Test-Coverage
url: https://github.com/SageSELab/Agentic-Pull-Request-Test-Coverage
commit: 8bd7ca541a19f549692d945ff0981c8a4560a8b3
studied: 2026-11-16
files_read: [README.md, side_by_side.tex, miss-category-side-by-side.tex, combined_miss_category_analysis.json, pr_task_type.csv, non_improving_prs.csv, python-pr-analysis/test_only_table.tex, python-pr-analysis/python_pull_requests.csv, python-pr-analysis/reverse-test-patch.py, python-pr-analysis/run_diff_coverage.sh]
---
Research artifact (ICSME 2026) measuring how much the tests that coding agents (OpenAI Codex, Copilot, Devin, Cursor, Claude Code) add in their pull requests raise diff coverage of the PR's own changed lines, in Python and Java projects, and which statement kinds stay uncovered.

## Items

### 1. technique: Isolate an agent's test contribution by filtering the PR patch to test-file chunks, running coverage with and without them, and intersecting each coverage report with the PR's added lines (diff coverage before vs after).
file: `python-pr-analysis/reverse-test-patch.py`
> """Filter git patches to keep only chunks that touch Python test files.
file: `python-pr-analysis/run_diff_coverage.sh`
> # Iterates over all .xml files in <artifacts_dir> and computes diff coverage,
> # pairing each XML with the matching .tsv in lines-added/.
file: `README.md`
> 3. **Diff coverage** — run the test suite at the pre-PR and post-PR commits,
>    intersect coverage with the PR diff (`run_diff_coverage.sh`,
>    `find-diff-coverage.py`, `code_plus_test_pr_diff_coverage.py`).

### 2. finding: Agent-added tests raised diff coverage of agent PRs from 24.8% to 34.5% (+9.6 pp, 136/605 improved, p < 0.001) in Python and from 70.5% to 86.1% (+15.6 pp, 23/64 improved, p < 0.001) in Java.
file: `side_by_side.tex`
> \newcommand{\JavaOverallBefore}{70.5}
> \newcommand{\JavaOverallAfter}{86.1}
> \newcommand{\JavaOverallDelta}{+15.6}
> \newcommand{\JavaOverallPctImp}{35.9}
> \newcommand{\JavaOverallImp}{23}
> \newcommand{\JavaOverallBuilt}{64}
> \newcommand{\JavaOverallP}{< 0.001}
file: `side_by_side.tex`
> \newcommand{\PythonOverallBefore}{24.8}
> \newcommand{\PythonOverallAfter}{34.5}
> \newcommand{\PythonOverallDelta}{+9.6}
> \newcommand{\PythonOverallPctImp}{22.5}
> \newcommand{\PythonOverallImp}{136}
> \newcommand{\PythonOverallBuilt}{605}
> \newcommand{\PythonOverallP}{< 0.001}
file: `side_by_side.tex`
> \caption{Diff-coverage before and after agent-written tests by PR category, compared between Java and Python. \textit{Before} denotes diff-coverage with only existing (pre-agent) tests; \textit{After} includes agent-added or agent-modified tests. pp = percentage points. Significance is assessed with the one-sided Wilcoxon signed-rank test ($H_1$: after $>$ before).}
limits: only PRs whose projects built (605 Python, 64 Java); one-sided Wilcoxon signed-rank; per-category gains not significant for several categories (e.g. Python test, refactor, docs); agents pooled.

### 3. finding: Agent test-only PRs in Python did not raise project coverage: 26.2% before vs 21.0% after (-5.2 pp, 182/386 improved, p = 1.000, not significant).
file: `python-pr-analysis/test_only_table.tex`
> \newcommand{\PythonTestOnlyOverallBefore}{26.2}
> \newcommand{\PythonTestOnlyOverallAfter}{21.0}
> \newcommand{\PythonTestOnlyOverallDelta}{-5.2}
> \newcommand{\PythonTestOnlyOverallPctImp}{47.2}
> \newcommand{\PythonTestOnlyOverallImp}{182}
> \newcommand{\PythonTestOnlyOverallBuilt}{386}
> \newcommand{\PythonTestOnlyOverallP}{1.000}
limits: Python only, 386 built PRs; project-level coverage, not diff coverage; the repo gives no explanation for the mean decrease.

### 4. finding: In agent PR diffs, error-handling lines are the least covered: Python try-catch 81.0% and throw 82.3% missed, Java try-catch 86.0% missed, versus Python assignment 63.1% and Java assignment 16.1%.
file: `miss-category-side-by-side.tex`
> \newcommand{\PythonMissCatTryCatchMiss}{81.0}
file: `miss-category-side-by-side.tex`
> \newcommand{\PythonMissCatThrowMiss}{82.3}
file: `miss-category-side-by-side.tex`
> \newcommand{\JavaMissCatTryCatchMiss}{86.0}
file: `miss-category-side-by-side.tex`
> \newcommand{\PythonMissCatAssignmentMiss}{63.1}
file: `miss-category-side-by-side.tex`
> \newcommand{\JavaMissCatAssignmentMiss}{16.1}
file: `miss-category-side-by-side.tex`
> \caption{Diff-coverage miss counts by Zhu et al. statement category, compared between Python and Java. \textit{Total} is the number of executable lines of that category across all merged PR diffs; \textit{Miss\%} is the fraction of those lines that existing tests did not cover. Categories follow Zhu, Whitehead, Sadowski, Song (SP\&E 45(11), 2015), adapted to srcML.}
limits: the caption says Miss% is relative to existing tests over merged PR diffs; Java try-catch total is only 43 lines; srcML-based categorization.
