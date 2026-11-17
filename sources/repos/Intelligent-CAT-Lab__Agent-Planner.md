---
repo: Intelligent-CAT-Lab__Agent-Planner
url: https://github.com/Intelligent-CAT-Lab/Agent-Planner
commit: 3c72ab7a965e3189123f7721e7cf8dfbd9a67ccb
studied: 2026-11-16
files_read: [README.md, plan_refiner/README.md, plan_refiner/config/default.yaml, plan_monitor/config/default_rules.json, plan_monitor/monitor.py, SWE-agent/sweagent/agent/monitor_agents.py, analysis/tables/cost_analysis.md, analysis/tables/ru_transition.md, analysis/tables/inefficiency_patterns.md, analysis/tables/trigger_type_refiner_coarse.md, analysis/tables/trigger_type_refiner_partial.md, analysis/plan-compliance/ANALYSIS.md, analysis/manual/r_to_u_case_studies.md, analysis/manual/per_instance_inspection.md]
---
Research artifact (LivePlan) that watches a programming agent's trajectory with a rule engine over phases and action graphs, and on rule firings either injects canned guidance or calls a separate LLM advisor for a single next step; evaluated with SWE-agent on SWE-bench Verified and Pro.

## Items

### 1. idea: Separate *when* to intervene in an agent run (cheap deterministic trajectory rules) from *what* to advise (an LLM called only when rules fire), to keep supervision cost low.
file: `README.md`
> - Invoked only when monitor rules fire and outside cooldown to minimize cost
>
> The two components work together: the monitor detects *when* intervention is needed; the advisor generates *what* to advise next.

### 2. technique: Actions are mapped to phases (navigate/reproduce, patch, validate); rules fire on skipped phases (blocking), 7 steps dwelling in one phase (non-blocking), self-loops/cycles of actions or thoughts (blocking), and re-viewing a location (non-blocking).
file: `plan_monitor/config/default_rules.json`
> "plan_compliance": {
>       "intended_plan": ["L", "P", "V"],
file: `plan_monitor/config/default_rules.json`
>       "dwell_L_navigate": {
>         "message": "You seem to navigate between files and code locations in the past {threshold} steps. You have the following options to explore next, which increases your chance to solve the problem: (1) keep exploring the code base as you do, but focus on the relevant code only; (2) create and run reproduction test to better localize the bug; (3) if you already have enough information, edit the source code to implement the fix.",
>         "threshold": 7
file: `plan_monitor/config/default_rules.json`
>     "oscillations": {
>       "block_execution": true,
>       "max_repeats": 5,

### 3. technique: The monitor checks a proposed action before it runs; if a blocking rule fires the action is not executed, monitor state is rolled back, and the assistant turn is dropped from history, leaving only the monitor message as a user turn.
file: `plan_monitor/monitor.py`
>         Temporarily updates graph and role_history to detect patterns. Reverts if blocking, commits if not.
file: `SWE-agent/sweagent/agent/monitor_agents.py`
>         # If monitor blocked execution, don't add assistant's action to history
>         # Only add the monitor message as user
>         if monitor_blocked:

### 4. technique: The advisor LLM gets the issue, only the trajectory since the last trigger, the triggered rule message as a hint, and its previous guidance; it may not emit commands or file paths, must output exactly one next step, and is rate-limited to every 5 steps.
file: `plan_refiner/config/default.yaml`
>   min_steps_between_refinements: 5
>   update_plan: false
>
>   # Prompt Assembly Configuration
>   trajectory_scope: "recent"
file: `plan_refiner/config/default.yaml`
>     - Do NOT output shell commands, code edits, file paths, or git operations.
file: `plan_refiner/config/default.yaml`
>     - Output EXACTLY ONE step.

### 5. finding: Against the no-intervention baseline, rule-triggered LivePlan converted unresolved-to-resolved far more often than it regressed (e.g. Verified/DeepSeek-V3: 76 gained, 21 lost; Pro/DeepSeek-V3: 35 gained, 3 lost); periodic advisor on Pro lost 16 for 35 gained.
file: `analysis/tables/ru_transition.md`
> Total: 264 for SWE-bench Pro, 500 for SWE-bench Verified.
file: `analysis/tables/ru_transition.md`
> | Periodic Advisor | RU | 16 | 13 | 18 | -- | -- | -- |
> |  | UR | 35 | 43 | 22 | -- | -- | -- |
file: `analysis/tables/ru_transition.md`
> | LivePlan | RU | 3 | 3 | 10 | 21 | 20 | 7 |
> |  | UR | 35 | 39 | 23 | 76 | 61 | 27 |
limits: incomplete instances counted as unresolved; baselines other than LivePlan reported only on SWE-bench Pro (264 instances); executors DeepSeek-V3, Gemini-2.5-Flash, MiniMax-M2.5; number of runs per config not stated; the authors' own case-study guide lists execution non-determinism and vanilla success "by chance" as possible causes of transitions.

### 6. finding: LivePlan cut average steps (Verified 47.6 to 39.8) but raised average total cost ($0.27 to $0.31 Verified, $0.35 to $0.48 Pro); the advisor itself cost $0.03 to $0.04 per instance.
file: `analysis/tables/cost_analysis.md`
> **Vanilla actor**: Avg Steps: 47.6, Avg Total Cost: $0.27, Avg Executor Cost: $0.27, Avg Advisor Cost: $0.00
> **LivePlan**: Avg Steps: 39.8, Avg Total Cost: $0.31, Avg Executor Cost: $0.28, Avg Advisor Cost: $0.03
file: `analysis/tables/cost_analysis.md`
> **Vanilla actor**: Avg Steps: 45.9, Avg Total Cost: $0.35, Avg Executor Cost: $0.35, Avg Advisor Cost: $0.00
> **LivePlan**: Avg Steps: 41.1, Avg Total Cost: $0.48, Avg Executor Cost: $0.44, Avg Advisor Cost: $0.04
limits: averages over three executor models; per-model rows vary (MiniMax-M2.5 Verified cost fell $0.30 to $0.25; DeepSeek-V3 Pro rose $0.04 to $0.15); refiner latency 5.8 to 39.5 s per call.

### 7. finding: Intervention sharply reduced action oscillation, e.g. on Verified/DeepSeek-V3 from 252 (50.4%) to 10 (2.0%) instances, while non-blocking dwell/repeat patterns stayed similar or rose.
file: `analysis/tables/inefficiency_patterns.md`
> | &nbsp;&nbsp;Oscillation | 229 (86.7%) | 46 (17.4%) | 165 (62.0%) | 36 (13.5%) | 20 (7.6%) | 2 (0.8%) | 252 (50.4%) | 10 (2.0%) | 271 (54.2%) | 105 (21.0%) | 25 (5.0%) | 4 (0.8%) |
limits: pattern counts come from the same rule detectors that trigger the intervention, so blocking rules partly suppress what they measure; none stated by the source.

### 8. finding: Only 130/605 (21.5%) of advisor guidances were judged followed by the next action; about half of the misses were the agent skipping a "review/navigate" step it had done in its thought and going straight to an edit.
file: `analysis/plan-compliance/ANALYSIS.md`
> **Model**: deepseek-chat-v3-0324 (swebench)
> **Result**: 130/605 (21.5%) follow guidance
> **Judge Model**: minimax/minimax-m3
file: `analysis/plan-compliance/ANALYSIS.md`
> **~50% of False cases** fall into this pattern:
limits: one executor model; LLM judge instructed to judge "primarily based on the action"; authors call the judge strict and propose a two-tier metric; not a measure of guidance quality.

### 9. instance: Advisor-induced regressions are attributed to four causes: misleading or secondary-issue guidance, run non-determinism, the executor failing to act on guidance, and the baseline succeeding by chance (unmeasured).
file: `analysis/manual/per_instance_inspection.md`
> 1. The intervention itself misleading, low quality, or focused on secondary issues (e.g., difficult test setup or environment configuration) rather than the core problem (can be found in <pr_description></pr_description>)?
> 2. Execution non-determinism? In the new run, the agent may have taken a different path and failed for reasons that never occurred in the vanilla trajectory.
> 3. The executor agent fail to follow or effectively act on the guidance provided by the refiner?
> 4. Did the vanilla agent succeed by chance? For example, due to potential data contamination or memorization of the solution. One possible indicator: submitting a patch with no testing.
