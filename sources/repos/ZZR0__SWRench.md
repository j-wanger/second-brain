---
repo: ZZR0__SWRench
url: https://github.com/ZZR0/SWRench
commit: 67ae1d4395ac05f800d62b0e13678eadeb9fa5c7
studied: 2026-11-16
files_read: [README.md, swrbench/evaluation_struct.py, swrbench/npr_review.py, swrbench/hybrid_review.py, swrbench/generation.py, swrbench/collect_pr_review.py, scripts/run_swr_agent.py]
---
SWRBench is a benchmark for LLM/agent pull-request code review: 1,000 real Python PRs (500 with reviewer-confirmed issues, 500 clean), several review baselines, and an LLM-as-judge scorer. The repo reports no result numbers; its value is in how ground truth is mined and how review output is judged.

## Items

### 1. technique: Ground truth for review agents is mined from PR history: an LLM extracts issues a reviewer raised and a later commit in the same PR fixed, then code rejects entries whose timestamps are out of order.
file: `swrbench/collect_pr_review.py`
> 1.  **Introduction:** The change/defect must be demonstrably introduced by an early commit *within this specific PR*. It should not be pre-existing code. Verify this using the commit diffs provided in the timeline.
> 2.  **Reviewer Discovery/Suggestion:** A **reviewer** (not the PR author) must explicitly point out the change/defect in a review comment or general PR comment. There must be clear textual evidence of the reviewer identifying the issue or suggesting the change.
file: `swrbench/collect_pr_review.py`
>         if safe_parse_time(defect_commit['date']) > safe_parse_time(pr_info['created_at']):
>             logging.warning(f"Defect commit {defect_commit['sha']} is after PR creation for {pr_info['pr_number']}")
>             static_metrics["defect_introducing_commit_time_filter"].append(pr_info['pr_number'])
>             return False

### 2. instance: Cross-run agreement of the LLM annotator was dropped as a filter because it discarded too many PRs; a max-severity >= 3 filter replaced it (unmeasured).
file: `swrbench/collect_pr_review.py`
>     # 多次运行结果一致性检查的要求可能太高了，导致很多PR被过滤掉，用严重性筛选可能更好
file: `swrbench/collect_pr_review.py`
>         max_severity = max([defect['severity_assessment']['severity_level'] for defect in pr_info['defects']])
>         if max_severity >= 3:
>             save_prs.append(pr_info)

### 3. technique: Review judge uses strict JSON-schema output, validates fields in code, and retries up to 3 times; point-level TP/FP/FN counts each ground-truth change as hit by at most one predicted point.
file: `swrbench/evaluation_struct.py`
>         "json_schema": {
>             "name": "evaluation",
>             "strict": True,
file: `swrbench/evaluation_struct.py`
>         *   If multiple predicted points seem relevant to a single ground truth change, choose the predicted point that provides the *most accurate and complete semantic* description of the ground truth change as the primary hit. A ground truth change should only be marked as hit by *one* predicted point at most.
file: `swrbench/evaluation_struct.py`
>     for i in range(3):
file: `swrbench/evaluation_struct.py`
>             analyzed_result['tp'] = len(hit_by_ids)
>             analyzed_result['fp'] = len(pred_point_ids - hit_by_ids)
>             analyzed_result['fn'] = len(gt_points) - len(hit_by_ids)

### 4. technique: Clean PRs (no defects) are scored with a separate judge prompt that checks whether the reviewer approves and rates the 1-10 severity of each false-positive point, so over-flagging is penalised.
file: `swrbench/evaluation_struct.py`
> Your task is to evaluate a predicted code review provided for a pull request (PR) that is known to be **clean** (i.e., it introduces no actual defects according to the ground truth).
> Your primary goals are:
> 1.  Determine if the predicted review correctly identifies the PR as clean/good.
> 2.  If the predicted review raises any issues (potential false positives), identify, categorize, and assess the **inherent severity** of each potential false positive using the provided definitions.
file: `swrbench/evaluation_struct.py`
>       "severity_score": "[Assign the score (1-10) based on the criteria in <ReferenceData><SeverityScale>]"

### 5. technique: Diff context packed under a token budget: files sorted largest-first, a 1500-token soft and 1000-token hard output reserve, overflow files listed by name only; tokens estimated as chars/3.
file: `swrbench/npr_review.py`
> OUTPUT_BUFFER_TOKENS_SOFT_THRESHOLD = 1500
> OUTPUT_BUFFER_TOKENS_HARD_THRESHOLD = 1000
file: `swrbench/npr_review.py`
>         # If the patch is too large, just show the file name
>         if total_tokens + new_patch_tokens > max_tokens_model - OUTPUT_BUFFER_TOKENS_SOFT_THRESHOLD:
file: `swrbench/npr_review.py`
> MORE_MODIFIED_FILES_ = "Additional modified files (insufficient token budget to process):\n"
file: `swrbench/npr_review.py`
>     def count_tokens(self, text: str) -> int:
>         return int(len(text) / 3)

### 6. technique: Review self-ensemble: several draft reviews are shuffled, stripped of think blocks, and an aggregator prompt deduplicates to 0-3 issues, keeping any security concern raised by even one draft.
file: `swrbench/npr_review.py`
>         random.shuffle(responses)
>         responses_str = "\n\n".join([f"<Start of Draft Review Report {i+1}>\n{res['response']}\n<End of Draft Review Report {i+1}>\n" for i, res in enumerate(responses)])
file: `swrbench/npr_review.py`
>     *   **Prioritize:** From the consolidated list, select the 0-3 most critical, impactful, or frequently mentioned issues. If multiple reports highlight the same or similar issues, it's a strong signal for inclusion.
file: `swrbench/npr_review.py`
>     *   If all reports state 'No' (or equivalent negative), then the consolidated answer can be 'No'. However, if even one report raises a credible concern, it should be included.

### 7. technique: On a failed model call the context budget is cut by 4000 tokens and the prompt rebuilt, up to 5 attempts.
file: `swrbench/npr_review.py`
>         if response is None:
>             set_max_tokens(get_max_tokens(args.model) - 4000)
file: `swrbench/npr_review.py`
>     while try_times < 5:

### 8. technique: Hybrid review feeds static-analyzer (pylint) output into the prompt, capped near 100000 chars, and asks the model to separate analyzer findings from its own.
file: `swrbench/hybrid_review.py`
>         output = os.popen(f"pylint --disable=C,W,E --score=no {file_path}").read()
file: `swrbench/hybrid_review.py`
>         if len(static_analyzer_output) > 100000:
>             break
file: `swrbench/hybrid_review.py`
>         "    *   Clearly differentiate between issues raised by the static analyzer and your own observations. You can cite the static analyzer where its findings are relevant or use it as a starting point for deeper investigation.\n"
