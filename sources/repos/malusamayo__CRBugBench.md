---
repo: malusamayo__CRBugBench
url: https://github.com/malusamayo/CRBugBench
commit: e8e585ee2a9bfa19002103d9a2bddaeb7aca49f8
studied: 2026-11-16
files_read: [README.md, scripts/summarize.py, tasks/fastapi_comment807/instruction.md, tasks/fastapi_comment807/task.toml, tasks/fastapi_comment807/environment/Dockerfile, tasks/fastapi_comment807/tests/llm_judge.py, tasks/fastapi_comment807/tests/judge_runtime.py, tasks/fastapi_comment807/tests/judge_common.py]
---
CRBugBench is a benchmark of 995 Harbor-format code-review tasks: a review agent reviews a real pull request blind, and an in-container LLM judge panel decides whether the review caught a known defect taken from a later fix or from a human reviewer's comment.

## Items

### 1. technique: Prevent answer leakage from git history: check out the PR's base commit, delete every ref and the partial-clone promisor markers, repack and prune, then fail the image build if any commit is unreachable from HEAD.
file: `tasks/fastapi_comment807/environment/Dockerfile`
> # The `.promisor` markers must go first: repo images are partial clones, and git
> # never prunes objects in a promisor pack, so `git gc` alone leaves the whole
> # future history (including the PR's merge commit) readable by sha. The final
> # check fails the build if any unreachable commit survived.
file: `tasks/fastapi_comment807/environment/Dockerfile`
>     if [ "$total" != "$reachable" ]; then echo "LEAK: $total commit objects vs $reachable reachable from HEAD"; exit 1; fi

### 2. technique: Grade a free-text review with a panel of three judge models given hidden ground truth; each says yes/partial/no, scored strict (yes only) and lenient (partial = 0.5), with consensus, any-judge and agreement rates reported alongside.
file: `tasks/fastapi_comment807/tests/judge_common.py`
> LEVEL_SCORE = {"yes": 1.0, "partial": 0.5, "no": 0.0}
file: `tasks/fastapi_comment807/tests/judge_runtime.py`
>     return {
>         "strict": sum(strict) / count,
>         "lenient": sum(lenient) / count,
>         "consensus": min(strict),
>         "any": max(strict),
>         "agreement": int(len(set(levels)) == 1),
>     }
file: `tasks/fastapi_comment807/task.toml`
> JUDGE_MODELS = "gpt-5.5,claude-opus-4.8,gemini-3.5-flash"

### 3. technique: The judge prompt asks for the specific defect (same behaviour, root cause and code), strict on substance and lenient on wording, and makes the judge split the review into discrete items with a parallel 0/1 match per item.
file: `tasks/fastapi_comment807/tests/llm_judge.py`
> Did the review identify THIS SPECIFIC defect: the same faulty behaviour and root
> cause, at the right code? Unrelated issues do NOT count. Be strict about
> substance and lenient about wording.
file: `tasks/fastapi_comment807/tests/llm_judge.py`
> Also break the review under test into its DISCRETE items -- each distinct finding,
> concern, or comment the reviewer raised, in the order they appear -- and for each
> item output 1 if THAT item identifies this defect or 0 otherwise.

### 4. technique: Failures count against the agent: an empty or missing review scores 0 without calling judges, and a trial with an agent error or no score counts as not detected in the summary.
file: `tasks/fastapi_comment807/tests/llm_judge.py`
>     if not review.strip() or not cases:
>         reason = "empty review" if not review.strip() else "no cases"
file: `scripts/summarize.py`
> A trial without a score
> (an agent error, or no review written) counts as not detected.

### 5. instance: Ground truth for review agents mined from history in two ways: the bug a later fix PR closed, traced back to the PR that introduced it, and the bugs human reviewers flagged on a snapshot (unmeasured).
file: `README.md`
> | `fix` | `<repo>_fix<fix-pr>_induce<pr>` | the PR that introduced a bug | the issue its later fix closed |
> | `comments` | `<repo>_comment<pr>` | the snapshot a human reviewer saw | the bugs that reviewer flagged |
