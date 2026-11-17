---
repo: Auto-CAP__AgentCAP
url: https://github.com/Auto-CAP/AgentCAP
commit: 809c303b50fe7819c7e13a0cd28afdab5533d6c9
studied: 2026-11-16
files_read: [README.md, docs/FINDINGS.md, docs/ANALYSIS.md, docs/RESEARCH_PLAN.md, docs/agents/strategies.md, docs/agents/concepts.md, agent_cap/agents/strategies.py, agent_cap/evaluators/gtfa_eval.py]
---
A benchmarking framework that measures cost, accuracy and performance of single-agent and multi-agent (plan-execute, supervisor, sequential) LLM setups across MCP-Atlas, MedAgentBench, FinanceBench, IMO AnswerBench and SWE-Bench, with a write-up of a heterogeneous planner/executor model matrix.

## Items

### 1. finding: Plan-execute beats single agent on MCP-Atlas, more for weaker models: GPT-5.4 65.4%→69.5%, GLM-5.1 57.0%→72.4%, MiniMax 52.0%→68.5%
file: `docs/FINDINGS.md`
> **Quantitative evidence.** On MCP-Atlas, plan-execute improves all tested API models: GPT-5.4 from 65.4% to 69.5% (+4.1%), GLM-5.1 from 57.0% to 72.4% (+15.4%), and MiniMax from 52.0% to 68.5% (+16.5%). On MedAgentBench with self-hosted models, the 9B model improves from 60.0% (homogeneous) to 88.0% when a 27B model provides the plan.
file: `docs/ANALYSIS.md`
> | GPT-5.4 | 69.1 ± 2.6 | 70.7 (+1.6pp) | 80.4 (+11.3pp) | GPT→MiniMax |
limits: MCP-Atlas subset of 60 tasks; the two docs disagree on the baselines (GPT-5.4 single 65.4% and PE 69.5% in FINDINGS vs 69.1 ± 2.6 and 70.7 in ANALYSIS; GLM single is 57.0 in one table and 0.312 in the cost table); number of runs behind the ± not stated.

### 2. finding: A weak planner makes plan-execute worse than a single agent: Qwen-4B scores 33.3 alone but 0.0 as a 4B×4B team, and 69.1 with a 27B executor
file: `docs/ANALYSIS.md`
> | Qwen-4B | 33.3 | 0.0 (−33.3pp) | 69.1 (+35.8pp) | 4B→27B |
file: `docs/ANALYSIS.md`
> **Observation**: PE consistently improves over single agent for API models (+1.6pp to +28.4pp). The gain is larger for cheaper models. For self-hosted, PE with a weak planner kills performance (4B×4B: 0.0), but a stronger planner rescues it (4B→27B: 69.1).
limits: one benchmark (MCP-Atlas, 60 tasks), one run per configuration as far as stated. In the 4B→27B row the 27B model is the executor, so "stronger planner rescues it" is the authors' wording, not what the configuration varies.

### 3. finding: A single agent with many tools often does nothing useful: it gave up with 0 tool calls on 9 tasks (15%) and thrashed to the 30-turn limit on 14 (23%); plan-execute fixed 8/9 and 11/14
file: `docs/ANALYSIS.md`
> | Gave up | 9 | 15% | 0 tool calls; outputs "I don't have that tool" |
> | Thrashing | 14 | 23% | Hits 30-turn limit; empty or near-empty output |
file: `docs/ANALYSIS.md`
> | Gave up (0 tool calls) | 8/9 | 1/9 | **89%** |
> | Thrashing (hit turn limit) | 11/14 | 3/14 | **79%** |
limits: one model (GLM-5.1), 60 MCP-Atlas tasks, failure modes labelled by the authors from trajectories.

### 4. finding: Which role to upgrade depends on the domain: a 9B→27B planner swap moves MedAgentBench 60.0%→92.0%, while a 9B→27B executor swap moves FinanceBench 20.0%→57.3%
file: `docs/FINDINGS.md`
> | MedAgentBench | 9B→27B planner: 60.0%→92.0% (+32.0%) | 9B→27B executor: 88.0%→92.0% (+4.0%) | Planner |
> | FinanceBench | 9B→27B planner: 60.0%→57.3% (−2.7%) | 9B→27B executor: 20.0%→57.3% (+37.3%) | Executor |
limits: one model pair (Qwen-3.5 9B and 27B); task counts per benchmark as in the analysis (MedAgentBench 60, FinanceBench 150 implied by "102/150"); no repeated runs stated.

### 5. finding: Planner cost is under 8% of a plan-execute run, so a strong planner plus cheap executor wins: GPT→MiniMax 0.804 at about $0.18/task vs GPT→GPT 0.707 at $0.83/task
file: `docs/ANALYSIS.md`
> | GPT→MiniMax | 0.804 | ~$0.26 | ~$10.80 | ~$11 | ~$0.18 | ~2% |
file: `docs/ANALYSIS.md`
> | GPT→GPT | 0.707 | $0.59 | $49.21 | $49.81 | $0.83 | 1% |
file: `docs/ANALYSIS.md`
> - Plan cost is always < 8% of total → planner choice is essentially free
file: `docs/FINDINGS.md`
> The best overall configuration on MCP-Atlas — GPT planner with MiniMax executor (80.4%) — outperforms the best homogeneous team (GLM×GLM: 72.4%) by 8.0% while costing approximately $0.10/task vs. $0.83/task for GPT×GPT. This is possible because planning requires a single LLM call (< 8% of total cost), while execution requires 8–20 calls (> 92% of total cost). Using an expensive model for the inexpensive role (planning) and a cheap model for the expensive role (execution) optimizes both accuracy and cost simultaneously.
limits: costs are estimates from list prices (GPT→MiniMax figures marked "~"); FINDINGS gives ~$0.10/task and ANALYSIS ~$0.18/task for the same configuration; 60 MCP-Atlas tasks.

### 6. finding: Claude as executor stops early on open-domain tool use: GPT→Claude scored 0.354 with avg 7.2 turns vs GPT→GPT 0.695 with 13.6 turns
file: `docs/ANALYSIS.md`
> **GPT→Claude** (acc=0.354, avg 7.2 turns) vs **GPT→GPT** (acc=0.695, avg 13.6 turns):
file: `docs/ANALYSIS.md`
> Claude averages 7.2 turns (vs GPT's 13.6). It doesn't persist through tool errors: after 2-5 tool calls with partial results, Claude outputs a short summary and stops, rather than iterating. This is the opposite of what's needed for tool-use tasks where persistence through errors is critical.
limits: MCP-Atlas, 60 tasks; GPT→GPT is given as 0.695 here and 0.707 in the accuracy matrix; the same executor ranks #1 on MedAgentBench, so the effect is domain-specific per the authors.

### 7. technique: Plan-execute runs the planner once with no tool schemas (only a text summary of the tools), then hands the executor "TASK + PLAN, Execute it now" for its tool loop
file: `agent_cap/agents/strategies.py`
>         tool_summary = await _tool_summary(tools)
>         planner.add_user(task.user_prompt + tool_summary)
>         plan_turn = await planner.step(tool_schemas=None)
>         plan_text = str(plan_turn.assistant.get("content") or "")
> 
>         exec_prompt = f"TASK: {task.user_prompt}\n\nPLAN:\n{plan_text}\n\nExecute it now."
file: `agent_cap/agents/strategies.py`
>         "You are a strategic planner. Produce a numbered, decision-complete plan "
>         "for an executor agent. Name the exact tool to call at each step when a "
>         "tool is needed. Do NOT execute the task yourself."
Code and docs differ: ANALYSIS.md Example B says the planner "first explores `/data` with `desktop-commander_list_directory`", but in this strategy the planner never receives tool schemas.

### 8. technique: Open-ended answers are judged per expert claim (fulfilled 1.0, partially 0.5, not 0.0), averaged into a coverage score that passes at 0.75, with numbers matching within 5%
file: `agent_cap/evaluators/gtfa_eval.py`
>         coverage_to_score = {
>             "fulfilled": 1.0,
>             "partially_fulfilled": 0.5,
>             "not_fulfilled": 0.0,
file: `agent_cap/evaluators/gtfa_eval.py`
>         pass_threshold: float = 0.75,
file: `agent_cap/evaluators/gtfa_eval.py`
>   * Values within 5% of the claimed number are considered matching
