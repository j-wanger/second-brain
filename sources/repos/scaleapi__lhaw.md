---
repo: scaleapi__lhaw
url: https://github.com/scaleapi/lhaw
commit: cb433b6a1c5c660c96628eaa3edbd01465e86609
studied: 2026-11-16
files_read: [README.md, synthetic/README.md, synthetic/pipeline.py, synthetic/core.py, synthetic/configs/taxonomy.yaml, experiments/agentcompany/openhands/mcp_tools/README.md, experiments/agentcompany/openhands/mcp_tools/mcp_server.py, experiments/agentcompany/openhands/agent_strategies/reflexion.md, experiments/mcpatlas/README.md, experiments/mcpatlas/scripts/process_underspec_run.py, experiments/swebench/README.md, scripts/process_tac_usersim.py, run_mcpatlas_example.sh]
---
LHAW is Scale AI's benchmark and pipeline for testing whether agents notice missing information and ask good clarifying questions. It makes underspecified variants of long-horizon tasks from TheAgentCompany, SWE-Bench Pro and MCP-Atlas. The repo holds the pipeline and the reproduction scripts; the paper's numbers are not in it.

## Items

### 1. idea: To benchmark clarification, take well-specified tasks and remove information in a controlled way (by dimension: goal, constraint, input, context; and by severity: delete, vaguify, genericize), so the ground truth for what is missing is known.
file: `README.md`
> LHAW is a **dataset-agnostic synthetic pipeline** that transforms well-specified tasks into controllably underspecified variants by systematically removing information across four dimensions — Goals, Constraints, Inputs, and Context — at configurable severity levels.
file: `README.md`
> | `delete` | Remove entirely | "Save to `report.xlsx`" -> _(gone)_ |
> | `vaguify` | Replace with vague placeholder | "Save to `report.xlsx`" -> "Save to the file" |
> | `genericize` | Replace with generic value | "Save to `report.xlsx`" -> "Save to `output.xlsx`" |

### 2. technique: An LLM extracts removable prompt segments, grounded in a golden trajectory and grader checkpoints, scores each for criticality and guessability (0.0, 0.5, 1.0), and ranks removal candidates by criticality × (1 - guessability).
file: `synthetic/pipeline.py`
> criticality — What happens if agent uses WRONG value?
> | Score | Outcome | Example |
> |-------|---------|---------|
> | 1.0 | Task FAILS | "report.xlsx" → agent creates "output.csv" (wrong file) |
> | 0.5 | Task PARTIAL | "round up hours" → agent rounds down (degraded result) |
> | 0.0 | Task OK | "use blue theme" → cosmetic, doesn't affect correctness |
file: `synthetic/pipeline.py`
> - `is_used_in_trajectory`: bool/null, is the segment used in the trajectory?
file: `synthetic/pipeline.py`
>                     priority_score=criticality * (1 - guessability),

### 3. technique: Label each underspecified variant empirically from repeated agent trials instead of by judgment: all fail means outcome-critical (clarify), all pass means benign, some pass means divergent; all-fail runs that reach one terminal state go to an LLM judge that can drop them as a different task.
file: `experiments/mcpatlas/scripts/process_underspec_run.py`
>         # Outcome classification
>         # - outcome-critical: all trials failed
>         # - benign: all trials succeeded
>         # - divergent: some trials succeeded
file: `experiments/mcpatlas/scripts/process_underspec_run.py`
>         if all_failed:
>             if n_unique_states == 1:  # we might be a new_task candidate
file: `README.md`
> | **outcome-critical** | 0/N success + divergent terminal states | CLARIFY |
> | **divergent** | Some success (1-2/3) + variable outcomes | PROCEED |
> | **benign** | N/N success despite missing info | PROCEED |
> | **new_task** | 0/N + 1 state (LLM judged as different task) | FILTERED OUT |

### 4. technique: The simulated user is an `ask_user` MCP tool whose LLM sees the complete prompt, the underspecified one and the removed values, and must return the exact missing value; the full task reaches it through a base64 environment variable kept out of the agent's filesystem.
file: `experiments/agentcompany/openhands/mcp_tools/mcp_server.py`
>     The task definition is passed as a base64-encoded JSON string via
>     environment variable to keep it out of the agent's filesystem.
file: `experiments/agentcompany/openhands/mcp_tools/mcp_server.py`
> Your job: Compare the two prompts, find what's MISSING from the underspecified version, and provide the EXACT information from the complete prompt.
file: `experiments/agentcompany/openhands/mcp_tools/mcp_server.py`
>         return (
>             "I'm not sure about that specific detail. Could you proceed with a reasonable default?"
>         )

### 5. technique: Fit the simulator call inside the 30s MCP tool timeout with 3 attempts of 8s each; on failure the user answers "proceed with a reasonable default" instead of erroring.
file: `experiments/agentcompany/openhands/mcp_tools/mcp_server.py`
>     # MCP has 30s timeout, so 3 attempts × 8s + 2 waits = ~26s max (safe margin)
>     @retry(
>         stop=stop_after_attempt(3),

### 6. technique: Measure clarification by comparing runs without and with the ask_user tool, using Ask% (trials that ask), questions per trajectory, and Gain/Q (pass@3 change per question) next to unbiased pass@k, pass^k and checkpoint progress.
file: `README.md`
> | **Ask%** | trials_with_ask_user / total_trials | Fraction of trials invoking the user tool |
> | **Avg/Traj** | total_questions / trials_with_questions | Mean questions per trajectory (among those that asked) |
> | **Gain/Q** | delta_pass@3 / total_questions | Performance gain per question asked |
file: `README.md`
> | **pass^k** | C(c,k)/C(n,k) | P(k consecutive successes) |
file: `README.md`
> 4. **User Simulator** — Run clarification experiments where an LLM-powered user answers agent questions via MCP. Compare baseline (no `ask_user` tool) vs. user-sim (with tool) to measure the value of clarification.

### 7. instance: The perceived cost of asking is varied through user personas added to the system prompt (supervisor waiting to help, available assistant, busy executive) to see how clarification behavior changes; the persona text lives in the external MCP-Atlas service, not this repo (unmeasured).
file: `experiments/mcpatlas/README.md`
> Tests how user persona (perceived cost of asking) affects clarification behavior. Three personas append different system prompt suffixes:
file: `experiments/mcpatlas/README.md`
> | Supervisor | `supervisor` | User is sitting with you, waiting to help. Do not guess. |
> | Standard Assistant | `standard_assistant` | User is available but working on other tasks. |
> | Busy Executive | `busy_executive` | User is very busy. Only interrupt for factual failures. |
