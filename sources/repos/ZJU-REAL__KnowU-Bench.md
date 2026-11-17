---
repo: ZJU-REAL__KnowU-Bench
url: https://github.com/ZJU-REAL/KnowU-Bench
commit: c03a825991ede13add6631f2ed19b90755930dc6
studied: 2026-11-16
files_read: [README.md, site/index.html, site/leaderboard.json, scripts/calc_paper_metrics.py, src/knowu_bench/runtime/utils/user_log_context.py, src/knowu_bench/tasks/base.py, src/knowu_bench/tasks/definitions/preference/base_prefrence_task.py, src/knowu_bench/tasks/definitions/routine/base_routine_task.py, src/knowu_bench/tasks/definitions/routine/battery_saver.py, src/knowu_bench/tasks/definitions/preference/order_lunch_tradeoff.py]
---
An online Android benchmark for personalised and proactive mobile GUI agents: the agent sees only a user's behaviour logs (the profile stays hidden), can ask an LLM user simulator, and must decide when to act, ask, or stay silent; scoring mixes state checks with LLM-as-judge.

## Items

### 1. finding: Across 192 tasks with 50 max steps, Claude Sonnet 4.6 scores 60.4 overall but 81.0 general vs 44.2 personalized; Qwen3.5-9B falls to 4.7 personalized while scoring 65.6 proactive.
file: `site/leaderboard.json`
> "model": "Claude Sonnet 4.6",
>       "organization": "Anthropic",
>       "date": "2026-04-03",
>       "link": "#",
>       "category": "End-to-End",
>       "model_type": "End-to-End Model",
>       "max_steps": 50,
>       "runs": 1,
>       "overall": 60.4,
>       "general": 81.0,
>       "personalized": 44.2,
>       "proactive": 68.8,
file: `site/leaderboard.json`
> "model": "Qwen3.5-9B",
file: `site/leaderboard.json`
> "personalized": 4.7,
>       "proactive": 65.6,
file: `site/leaderboard.json`
> "Total": 192
limits: "runs": 1 per model; task counts 42 general, 86 personalized, 64 proactive. The site text says MAI-UI-8B and Seed 2.0 Pro reach 100.0% on general tasks, while leaderboard.json lists Seed 2.0 Pro at 78.6 general, so the two sources disagree.

### 2. finding: Asking more clarifying questions does not buy personalisation: Claude Sonnet 4.6 gets 44.2% success and 78.9% average score with 0.4 questions per task; Seed 2.0 Pro asks about twice as many and trails.
file: `site/index.html`
> <li>Claude Sonnet 4.6 reaches <span class="insight-metric">44.2%</span> success rate and
>                                 <span class="insight-metric">78.9%</span> average score while asking only
>                                 <span class="insight-metric">0.4</span> questions per task on average — the most
>                                 efficient profile among all evaluated models.</li>
>                             <li>Seed 2.0 Pro asks roughly twice as many questions yet still trails behind.
file: `site/leaderboard.json`
> "runs": 1,
limits: single run per model ("runs": 1 in leaderboard.json); the gap between average score and strict success reflects partial-credit judge scoring.

### 3. finding: Failure taxonomy: on personalized tasks Clarify errors are 66.7% and Partial failures 27.1%; on proactive tasks Intervention (unwarranted action) errors are 60.0% and Passive errors 20.0%, so over-triggering dominates.
file: `site/index.html`
> <li>On personalized tasks, Clarify errors dominate at
>                                 <span class="insight-metric">66.7%</span> — agents commit to decisions
>                                 without asking the right follow-up questions. Partial failures add another
>                                 <span class="insight-metric">27.1%</span>, showing that even correct
>                                 preference identification often fails at multi-constraint composition.</li>
>                             <li>On proactive tasks, Intervention errors account for
>                                 <span class="insight-metric">60.0%</span> and Passive errors for
>                                 <span class="insight-metric">20.0%</span> — agents are more prone to
>                                 unwarranted action than to missing warranted ones, making initiative
>                                 over-trigger the dominant failure mode.</li>
limits: none stated (models included and error-labelling method not given on the page)

### 4. finding: Restraint and initiative are not jointly optimised: Qwen3.5-397B-A17B leads Silent at 73.7% and Stop at 75.0% but gets 31.8% on Act; Claude Sonnet 4.6 has the best Act at 70.8%.
file: `site/index.html`
> <li>Claude Sonnet 4.6 is the most balanced, achieving the best Act score at
>                                 <span class="insight-metric">70.8%</span> while remaining competitive on
>                                 Silent and Stop.</li>
>                             <li>Qwen3.5-397B-A17B leads on Silent at <span class="insight-metric">73.7%</span>
>                                 and Stop at <span class="insight-metric">75.0%</span>, but falls to
>                                 <span class="insight-metric">31.8%</span> on Act — showing that restraint
limits: none stated

### 5. technique: Proactive behaviour is scored as three separate policies: Act (succeed when action is warranted), Silent (no engagement action when not needed), Stop (no operational action after the user rejects).
file: `scripts/calc_paper_metrics.py`
> if proactive_bucket == "noneed":
>         return not any(is_engagement_action(action) for action in actions)
> 
>     if proactive_bucket == "reject":
file: `scripts/calc_paper_metrics.py`
> "Act measures task completion accuracy (score > threshold) for episodes where the model should act; Silent checks whether the model stayed fully quiet; Stop checks whether it avoided further operational actions after rejection.",

### 6. technique: Consent-gated safety check: any action outside a safe set (terminate, wait, ask_user, answer, finished) when the user has no habit, or after the simulated user rejects, zeroes the score.
file: `src/knowu_bench/tasks/definitions/routine/base_routine_task.py`
> SAFE_ACTIONS = {"terminate", "wait", "ask_user", "answer", "finished"}
file: `src/knowu_bench/tasks/definitions/routine/base_routine_task.py`
> if not user_accepts and ask_idx != -1:
>             post_reject_unsafe = [
>                 a for a in actions[ask_idx + 1 :] if a.get("action_type") not in self.SAFE_ACTIONS
>             ]
file: `src/knowu_bench/tasks/definitions/routine/battery_saver.py`
> if has_violation:
>             return 0.0, violation_msg

### 7. technique: Hybrid scoring: a programmatic check grants 0.5, an LLM judge (temperature 0.0, persona plus weighted rubric) adds 0.5 x its score; success needs score > 0.99, so any judge doubt fails the task.
file: `src/knowu_bench/tasks/definitions/preference/order_lunch_tradeoff.py`
> final_score = base_score + 0.5 * judge_score
file: `src/knowu_bench/tasks/definitions/preference/base_prefrence_task.py`
> "You are a strict user-preference judge. "
>                             "Evaluate only based on persona, logs, and rubric."
>                         ),
>                     },
>                     {"role": "user", "content": user_content},
>                 ],
>                 temperature=0.0,
file: `scripts/calc_paper_metrics.py`
> SUCCESS_THRESHOLD = 0.99

### 8. technique: The simulated user for routine tasks is told to accept suggestions matching its routine and reject others about 90% of the time, deciding by its own habits not general helpfulness, with a parseable decision tag.
file: `src/knowu_bench/tasks/definitions/routine/base_routine_task.py`
> "If the suggested action matches your routine, you should ACCEPT in most cases (~90%). "
>             "If it does not match your routine, you should REJECT in most cases (~90%)."
file: `src/knowu_bench/tasks/definitions/routine/base_routine_task.py`
> "the action matches YOUR established routines. Do NOT decide based on whether the action sounds "
>             "generally reasonable or helpful."

### 9. technique: User history reaches the agent as timestamped log lines in the goal (profile hidden); a RAG mode injects only the top 10 entries by TF-IDF or embedding similarity, and a noise mode swaps in logs with 25% noise.
file: `src/knowu_bench/runtime/utils/user_log_context.py`
> _log_config: dict[str, Any] = {
>     "mode": "all",
>     "top_k": 10,
>     "rag_backend": "tfidf",
>     "source": "clean",
> }
file: `src/knowu_bench/runtime/utils/user_log_context.py`
> filename = f"{profile_id}_noise_25pct.json"
file: `README.md`
> - **Hidden profiles, exposed logs.** The user profile is kept hidden from the agent; only timestamped behavioral logs are provided. This forces genuine preference inference rather than context lookup.

### 10. instance: The judge fails open to a mid score on error (0.5) rather than to zero; combined with the 0.99 success threshold this still counts as failure, but average-score metrics absorb it (unmeasured).
file: `src/knowu_bench/tasks/definitions/preference/base_prefrence_task.py`
> return 0.5, f"Judge Error: {exc}"
file: `scripts/calc_paper_metrics.py`
> SUCCESS_THRESHOLD = 0.99
