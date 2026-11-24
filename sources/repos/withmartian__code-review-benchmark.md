---
repo: withmartian__code-review-benchmark
url: https://github.com/withmartian/code-review-benchmark
commit: e616e849755441da38f18bf3adba2c9583b03803
studied: 2026-11-16
files_read: [README.md, methodology/summary.md, methodology/full.md, offline/README.md, online/README.md, online/etl/llm/prompts.py, offline/code_review_benchmark/step3_judge_comments.py, offline/code_review_benchmark/step2_5_dedup_candidates.py, offline/analysis/score_profiles.py]
---
An open benchmark for AI code review agents: an offline set of 50 PRs with human-curated golden comments scored by an LLM judge, plus an online pipeline that scores review bots on fresh GitHub PRs against what developers actually fixed afterwards.

## Items

### 1. idea: Pair a controlled offline benchmark with an online behavioral one and check each against the other, so Goodhart drift in the offline measure is detected.
file: `methodology/summary.md`
> The offline benchmark can make fair tool-to-tool comparisons; the online benchmark can't (you can't run two tools on the same repo, and tool adoption correlates with repo characteristics). But the offline benchmark might measure the wrong thing. The online benchmark catches that. By checking one against the other, we keep the measure aligned with intent.

### 2. technique: Online ground truth is the developer's post-review commits: one LLM call extracts bot findings, another extracts issues fixed after review, a third judges which findings match a fix to give precision and recall.
file: `online/etl/llm/prompts.py`
> EXTRACT_HUMAN_ACTIONS = """You are analyzing post-review commit diffs to extract every concrete code issue that was fixed or improved AFTER the bot reviewed the PR.
>
> These extracted issues are ground-truth labels — the actual problems that existed in the code the bot reviewed. Your job is to read the diffs and identify each distinct issue that was addressed.
file: `online/etl/llm/prompts.py`
> Only extract findings grounded in the bot's comments. Do not invent findings solely from the
> commit diff. Use the commit diff only to understand code context for a comment.

### 3. technique: Before judging, an LLM groups duplicate review candidates (same problem, fixable by one change; when in doubt keep separate); a judge match then propagates to siblings so duplicates are not counted as false positives.
file: `offline/code_review_benchmark/step2_5_dedup_candidates.py`
> Two candidates are duplicates ONLY IF:
> - They describe the same problem AND
> - A single code change would fix both (i.e., they would be one bug report)
file: `offline/code_review_benchmark/step2_5_dedup_candidates.py`
> When in doubt, keep candidates separate — it is better to leave a duplicate
> ungrouped than to incorrectly merge two distinct issues.
file: `offline/code_review_benchmark/step3_judge_comments.py`
>             # Propagate to duplicate siblings so they aren't counted as FPs
>             for sibling in sibling_map.get(candidate, set()):
>                 candidate_matched[sibling] = True

### 4. technique: Semantic-match LLM judge compares each candidate to each golden comment, returning JSON with reasoning, match and confidence; the highest-confidence match wins per golden comment.
file: `offline/code_review_benchmark/step3_judge_comments.py`
> - Determine if the candidate identifies the SAME underlying issue as the golden comment
> - Accept semantic matches - different wording is fine if it's the same problem
> - Focus on whether they point to the same bug, concern, or code issue
file: `offline/code_review_benchmark/step3_judge_comments.py`
>         if result.get("match") and result.get("confidence", 0) > golden_matched[golden]["best_confidence"]:

### 5. technique: Category scoring profiles (Strict 139, Core 158, All 173 golden comments); a match to a category outside the active profile is "matched-excluded", neither rewarded nor penalized; F-beta 0.5 to 3.0 weights recall.
file: `offline/README.md`
> | **Strict** | bug, security, concurrency, data, api | 139 |
> | **Core** (default) | Strict + perf, test_gap, doc_defect | 158 |
> | **All** | Core + style, speculative | 173 |
>
> When a tool matches a golden comment whose category is *excluded* by the active profile, that match is **matched-excluded** — neither rewarded nor penalized. This prevents verbose tools from being punished for catching real-but-minor issues.
>
> The dashboard supports F-beta scoring (β = 0.5 to 3.0). F1 weights precision and recall equally; F2 weights recall 4x more, reflecting the real-world cost asymmetry where missed bugs are worse than false alarms.
file: `offline/analysis/score_profiles.py`
> PROFILE_CATEGORIES: dict[str, frozenset[str]] = {
>     "strict": frozenset({"bug", "security", "concurrency", "data", "api"}),

### 6. finding: Across three judge models (Claude Opus 4.5, Claude Sonnet 4.5, GPT-5.2) on the offline set, the top 5 tools are identical and most tools vary by at most 2 rank positions.
file: `README.md`
> **Judge model variance**: Different LLM judges can score differently. We mitigate this by storing results per judge model and reporting which model was used. The offline benchmark has been evaluated with Claude Opus 4.5, Claude Sonnet 4.5, and GPT-5.2 — the top 5 tools are identical across all three judges, with most tools varying by at most 2 rank positions.
file: `methodology/full.md`
> - The judge uses three models with consistent rankings, but has not been formally calibrated against human annotations (§9).
limits: 50 PRs, 173 golden comments; judge not formally calibrated against human annotations; static dataset with training-leakage risk; sparse style coverage (~10 across 50 PRs) so some correct style findings count as false positives.

### 7. idea: Gold sets cap recall at human performance and penalize superhuman finds; over-generate candidate bugs with LLMs and filter with humans or judges, since recognition is easier than generation.
file: `methodology/summary.md`
> - *Over-generate and filter.* Use LLMs to generate candidate bugs, then use humans (or calibrated judges) to filter. Recognition is easier than generation, so this captures bugs humans wouldn't have spotted on their own but can verify when shown.

### 8. idea: "Not acted on" is not "wrong": condition precision on an explicit user preference spec (agents.md / claude.md) given to both the reviewer under test and the grader.
file: `methodology/summary.md`
> We address this by conditioning on explicit user preferences — primarily agents.md and claude.md files. The same spec is given to the tool under evaluation and to the grader, so both metrics are measured against the same standard.

### 9. instance: The code-review benchmark's authors state the limits of measuring review bots in real use. It gives no counterfactuals and confounds tool adoption with repository traits. It cannot separate model quality from harness quality, and it cannot measure new or private tools (unmeasured)
file: `methodology/full.md`
> You can't get counterfactuals. You can't run two tools on the same repo — if only one is installed you don't have a comparison, and if both are installed they have access to each other's output. Even forking the repo and running a second tool separately means you've left the in-the-wild setting. Tool adoption also correlates with repo characteristics — maybe one language tends toward a particular tool, or repos that are easier to review use a less expensive tool. These distributional differences make direct tool-to-tool comparison unreliable.
>
> You can't separate model quality from harness quality. The online benchmark measures the full product — model plus the harness around it (context gathering, prompt engineering, output formatting, integration). A mediocre model with an excellent harness could outperform a better model with a worse one. The online benchmark can't decompose what's driving performance. This is a fundamental confound: if you want to know which model is better, you need to hold the harness constant, which only the offline benchmark with a standardized evaluation harness can do.
>
> You can't measure new or private tools. There's no in-the-wild data for a tool that hasn't been publicly deployed, or a new model that hasn't been integrated into a product yet.
decision: evaluation/10 (condition): Says what real-use measurement cannot carry: head-to-head comparison, model versus harness credit, and undeployed tools. Those stay offline.
