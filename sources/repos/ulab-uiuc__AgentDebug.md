---
repo: ulab-uiuc__AgentDebug
url: https://github.com/ulab-uiuc/AgentDebug
commit: 7740fe3a5c4822b2143cbde78ecfffeace0bb166
studied: 2026-11-16
files_read: [README.md, detector/README.md, detector/critical_error_detection.py, detector/fine_grained_analysis.py, detector/error_definitions.py, agentdebug/environments/prompts/alfworld.py, agentdebug/memory/summarized_memory.py, agentdebug/environments/env_manager.py, agentdebug/rollout/rollout.py]
---
Research code for "Where LLM Agents Fail and How They Can Learn From Failures": an error taxonomy (17 types across memory, reflection, planning, action, system), annotated failure trajectories from ALFWorld, GAIA and WebShop, and a two-stage LLM-judge pipeline that finds the root-cause step of a failed trajectory.

## Items

### 1. idea: Debug a failed agent run by finding the earliest root-cause error, defined counterfactually as the one whose sole correction would have let the trajectory succeed, not the most severe-looking error.
file: `detector/critical_error_detection.py`
> KEY DECISION PRINCIPLE:
> Think globally: "What was the FIRST decision or error that doomed this trajectory to failure?"
> NOT: "Which error type seems most severe based on a predefined scale?"
>
> The critical error is the one where, if we could go back in time and fix ONLY that error, the entire trajectory would likely succeed.

### 2. technique: Two-stage judge: stage 1 calls an LLM per step per module (memory, reflection, planning, action, plus system) against taxonomy definitions; stage 2 feeds all step findings to an LLM that returns critical step, root cause, correction guidance and cascading effects as JSON.
file: `detector/fine_grained_analysis.py`
>         for module_name in ['memory', 'reflection', 'planning', 'action']:
>             module_content = modules.get(module_name, "")
file: `detector/critical_error_detection.py`
> @dataclass
> class CriticalError:
>     """Critical error identification result"""
>     critical_step: int
>     critical_module: str
>     error_type: str
>     root_cause: str
>     evidence: str
>     correction_guidance: str
>     cascading_effects: List[Dict[str, Any]]
>     confidence: float

### 3. technique: The agent is prompted to emit tagged memory, reflection, plan and action sections each step, so a judge can attribute an error to one module; each module is judged only against the same step's upstream modules.
file: `agentdebug/environments/prompts/alfworld.py`
> You should first recall relevant past experiences and reason from our conversation history, then MUST summarize within <memory> </memory> tags like this:
file: `detector/fine_grained_analysis.py`
>   * Memory: Should correctly summarize/recall from the current step input only
>   * Reflection: Should correctly reflect based on current input + this step's Memory output
>   * Planning: Should plan reasonably based on current input + this step's Memory & Reflection outputs
>   * Action: Should execute correctly based on current input + this step's Planning output

### 4. technique: Judge output is checked against a structural rule (step 1 cannot hold a memory or reflection error); on violation it re-asks with an explicit warning, up to 2 retries, then returns an "analysis_failure" marked for manual review with confidence 0.0.
file: `detector/critical_error_detection.py`
>         if critical_error and critical_error.critical_step == 1 and critical_error.critical_module in ['memory', 'reflection']:
>             logger.warning(f"Invalid analysis detected: Step 1 with {critical_error.critical_module} error")
>
>             # Retry up to 2 times
>             if retry_count < 2:
file: `detector/critical_error_detection.py`
>                     error_type='analysis_failure',
>                     root_cause="LLM repeatedly identified invalid step 1 memory/reflection error after 3 attempts",
>                     evidence=f"Failed analysis: {critical_error.critical_module}/{critical_error.error_type}",
>                     correction_guidance="Manual review required",
>                     cascading_effects=[],
>                     confidence=0.0

### 5. technique: History compression into a fixed labeled state snapshot (location, inventory, discovered objects, key events) capped at 600 characters and facts only; on API failure it falls back to the last 3 raw steps.
file: `agentdebug/memory/summarized_memory.py`
> Output EXACTLY these labeled lines (one line each, ASCII only):
> Task:
> Location: <last known location or 'unknown'>
> Inventory: <items held or 'none'>
> Discovered: <key objects/containers with states; aggregate sets; limit to top 5>
> KeyEvents: <1-2 important actions and outcomes>
>
> Rules:
> - Facts only; no suggestions or analysis.
> - Do not copy long quotes; use key nouns.
> - If unknown, write 'unknown'.
> - Total length <= 600 characters.
file: `agentdebug/memory/summarized_memory.py`
>     if not api_key:
>         # Fallback: return truncated recent history
>         return "\n".join(history_steps[-3:])  # Last 3 steps

### 6. finding: The README reports that AgentDebug feedback improves all-correct accuracy by 24%, step accuracy by 17%, and task success by up to 26%.
file: `README.md`
> | All-Correct Accuracy | +24% |
> | Step Accuracy | +17% |
> | Task Success Rate | Up to +26% |
limits: none stated in the repo (no baseline, model, dataset split or trial count given; details are in the arXiv paper, not this repo; the repo contains no code for the feedback-and-rerun stage).
