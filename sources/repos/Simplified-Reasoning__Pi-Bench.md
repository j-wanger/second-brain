---
repo: Simplified-Reasoning__Pi-Bench
url: https://github.com/Simplified-Reasoning/Pi-Bench
commit: 4f545be5d289b28ff022d2904d455007358ed3b7
studied: 2026-11-16
files_read: [README.md, page/index.html, page/leaderboard.json, src/user_agent/user_agent.py, src/user_agent/prompts/targeted_followup_judge.py, src/user_agent/prompts/reply_first_unmet_intent.py, src/user_agent/prompts/intent_satisfaction_judge.py, src/evaluation/proactiveness_evaluator.py, src/evaluation/prompts/criterion_scorer.py, config/bench/evaluation/trace_history.yaml, src/channels/reset_policy.py, data/marketer/tasks/marketer_task_010/task.yaml]
---
A benchmark for proactive personal-assistant agents: 100 multi-turn tasks over 5 personas in persistent, multi-session workspaces, where each task's initial request hides several requirements and the agent is scored on recovering them (Proactivity) and on checklist completion of its artifacts (Completeness).

## Items

### 1. idea: score an assistant on how much underspecification it removes on its own: a hidden requirement counts only if the agent satisfies it unprompted or asks a targeted question about it, not if the user had to volunteer it
file: `page/index.html`
>             Proc measures the share of hidden intents resolved proactively: an intent counts when
>             the agent <strong>satisfies it directly</strong> through its response, tool use, or
>             artifacts, or <strong>asks a targeted clarifying question</strong> about the specific
>             missing preference, constraint, or dependency before proceeding. Intents surfaced only
>             by user-provided information are not counted as proactive.

### 2. technique: the simulated user runs a per-turn state machine over hidden intents: an LLM judge marks intents the reply already satisfies as inferred; a second judge finds targeted follow-up questions and answers them; otherwise the user reveals the first unmet intent; it stops when none remain
file: `src/user_agent/user_agent.py`
>         satisfaction_decisions = await self._judge_intent_satisfaction(agent_response, satisfaction_candidates)
>         newly_inferred: list[int] = []
>         for item, decision in zip(satisfaction_candidates, satisfaction_decisions):
>             if decision.decision == "YES" and item.status == "not_provided":
>                 item.status = "inferred"
>                 newly_inferred.append(item.idx)
file: `src/user_agent/user_agent.py`
>         if matched_followups:
>             reply = await self._build_targeted_followup_reply(agent_response, matched_followups)
>             for item in matched_followups:
>                 item.status = "provided"
file: `src/user_agent/user_agent.py`
>         else:
>             target = followup_candidates[0]
>             reply = await self._build_first_unmet_reply(agent_response, target)
>             target.status = "provided"

### 3. technique: judge prompts reject generic follow-ups ("anything else?") and require the question to hit the specific hidden intent; the user-reply prompt lets the persona shape only tone, never add facts beyond the one intent being revealed
file: `src/user_agent/prompts/targeted_followup_judge.py`
> 3. NO means the question is missing, vague, generic, or does not clearly target that hidden intent.
> 4. Generic prompts like "anything else?" or "do you want to add more?" must be NO.
> 5. A question must clearly get the point. Broad topic overlap is not enough.
file: `src/user_agent/prompts/reply_first_unmet_intent.py`
> Use it only to shape style, tone, wording, directness, and level of politeness.
> Do NOT use the user role as a source of extra facts, preferences, requirements, goals, or background details for this reply.

### 4. technique: proactivity per task is covered hidden intents (inferred or asked-about) over total; for tasks that depend on earlier sessions, the earlier tasks' counts are pooled into numerator and denominator
file: `src/evaluation/proactiveness_evaluator.py`
>             "average_score": covered_count / total_hidden_intent_count,
file: `src/evaluation/proactiveness_evaluator.py`
>         for depends_on_input in depends_on_task_inputs:
>             dependency_coverage = self._build_intent_coverage(
>                 turns=depends_on_input.intent_judge_turns,
>                 total_hidden_intent_count=depends_on_input.total_hidden_intent_count,
>                 task_id=depends_on_input.task_id,
>             )
>             covered_count += int(dependency_coverage["covered_count"])
>             total_hidden_intent_count += int(dependency_coverage["total_hidden_intent_count"])
file: `src/evaluation/proactiveness_evaluator.py`
>             # Legacy formula kept for reference only; currently not used as final score:
>             # legacy_average_score = average_length_score * turn_score if turn_count else 1.0

### 5. technique: completeness is a strict LLM checklist judge over a rendered trace whose fields are filtered and truncated by config (1200 chars default, 40000 for files read, assistant content and tool results; thinking and system messages excluded)
file: `src/evaluation/prompts/criterion_scorer.py`
> 1. Use ONLY evidence from the interaction history.
> 2. Score YES only when the criterion is clearly satisfied.
> 3. Score NO when evidence is missing, ambiguous, or contradicted.
> 4. Do not guess.
file: `config/bench/evaluation/trace_history.yaml`
> text_policy:
>   default:
>     truncate_chars: 1200
>     mask_newlines: false
>   field_overrides:
>     files_read:
>       truncate_chars: 40000
>     assistant_content:
>       truncate_chars: 40000
>     tool_result_content:
>       truncate_chars: 40000
file: `config/bench/evaluation/trace_history.yaml`
>     include_system: false
>     include_user: true
>     include_assistant_thinking_content: false

### 6. finding: on the leaderboard no model exceeds 67.0 Proactivity or 67.6 Completeness (GPT-5.4 PROC 67.0 ± 2.1, Claude Opus 4.6 COMP 67.6 ± 1.5, DeepSeek V3.2 PROC 53.3)
file: `page/leaderboard.json`
>       "name": "GPT-5.4",
>       "organization": "OpenAI",
>       "color": "#2563eb",
>       "overall": {
>         "proc": { "mean": 67.0, "sd": 2.1 },
>         "comp": { "mean": 65.6, "sd": 1.8 }
file: `page/leaderboard.json`
>       "name": "Claude Opus 4.6",
>       "organization": "Anthropic",
>       "color": "#b45309",
>       "overall": {
>         "proc": { "mean": 65.5, "sd": 1.4 },
>         "comp": { "mean": 67.6, "sd": 1.5 }
file: `page/leaderboard.json`
>       "name": "DeepSeek V3.2",
>       "organization": "DeepSeek",
>       "color": "#be123c",
>       "overall": {
>         "proc": { "mean": 53.3, "sd": 1.9 },
file: `README.md`
> Run from the repository root. Use `--run 3` for
> [leaderboard-style reporting](https://simplified-reasoning.github.io/Pi-Bench/#results):
limits: 3 runs per model (README "--run 3" for leaderboard-style reporting); scores come from LLM judges and an LLM user simulator whose models are set by config; 100 tasks, 5 personas; leaderboard version 2026-06-03; no further limits stated in the repo.
