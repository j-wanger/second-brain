---
repo: MaximeRobeyns__self_improving_coding_agent
url: https://github.com/MaximeRobeyns/self_improving_coding_agent
commit: ed8275dca4d3c5dbf77229964351fe9b424797dc
studied: 2026-11-16
files_read: [README.md, base_agent/README.md, base_agent/agent_change_log.md, base_agent/description.txt, runner.py, base_agent/agent.py, base_agent/src/oversight/overseer.py, base_agent/src/utils/archive_analysis.py, base_agent/src/agents/base_agent.py, base_agent/src/types/agent_types.py, base_agent/src/tools/reasoning_structures/meta_improvement.py, base_agent/src/llm/providers/anthropic.py]
---
SICA: a research coding agent that alternates between running itself on benchmarks and editing its own codebase, keeping an archive of every agent version with its scores, costs and traces. The repo ships the loop, the base agent (sub-agents, tools, an asynchronous LLM overseer) and the benchmark runners; it reports no numbers itself (results are in the linked workshop paper).

## Items

### 1. technique: Pick the parent for the next self-edit as the newest agent version whose mean score reaches the best version's lower confidence bound, not simply the best or the latest.
file: `runner.py`
> # Get the lower confidence bound of the best performing agent
> best_lower_bound = best_stats["ci_lower"]
file: `runner.py`
> current_mean = stats.loc[i, "target_score"]
file: `runner.py`
> if current_mean >= best_lower_bound:
> return i

### 2. technique: Agent utility counts a benchmark score only if the run stayed within $3 and 5 minutes and did not time out; any budget violation scores 0.
file: `base_agent/src/utils/archive_analysis.py`
> cost_limit: float = 3.0,  # Maximum allowed cost in dollars
> time_limit: float = 5 * 60,  # Maximum allowed time in seconds
file: `base_agent/src/utils/archive_analysis.py`
> if (self.avg_score > 0.0 and  # Any positive score counts as partial success
> self.cost <= cost_limit and
> self.time <= time_limit and
> not self.timed_out):
> return self.avg_score  # Return the actual score for partial credit
> else:
> return 0.0  # Failure if any constraint is violated

### 3. technique: An asynchronous LLM overseer reads a summarized call-graph of the running agents, emits a structured judgement (progressing, looping, whom to notify), schedules its next check by time or event count, and may cancel an agent only after notifying it once.
file: `base_agent/src/oversight/overseer.py`
> is_looping: bool = Field(
> ..., description="Whether the currently running agent appears to be looping"
> )
file: `base_agent/src/oversight/overseer.py`
> next_check_type: str = Field(
> default="time", description="How to schedule next check: 'time' or 'events'"
> )
file: `base_agent/src/oversight/overseer.py`
> - You may cancel an agent if it is no longer making progress, wasting resources, or very clearly going down the wrong path or deviating from its instructions. YOU MUST make at least one attempt to notify the agent of its wrongdoings before issuing a cancellation command.
file: `base_agent/src/oversight/overseer.py`
> model: The LLM model to use for analysis - try to use a different
> model to the main loop model.

### 4. technique: The overseer keeps state across its own stateless calls through a notes_for_next_iteration field it writes and reads back on the next check.
file: `base_agent/src/oversight/overseer.py`
> notes_for_next_iteration: Optional[str] = Field(
> default=None,
> description="Any notes you wish to leave to your next iteration. This allows you to persist state, observations or hypotheses across iterations",
> )

### 5. technique: Cost budget alerts are injected into the running agent's context at spend ratios 0.50, 0.80, 0.90 and 0.95, and the run shuts down when the threshold is reached.
file: `base_agent/agent.py`
> thresholds = [0.50, 0.80, 0.90, 0.95]  # 50%, 20%, 10%, 5% remaining
file: `base_agent/agent.py`
> content=f"BUDGET ALERT: You have approximately {remaining_percent:.1f}% of cost budget remaining (${remaining_budget:.4f} of ${cost_threshold:.4f})",
file: `base_agent/agent.py`
> if current_cost >= cost_threshold:

### 6. technique: Context is rebuilt as a filtered view of a global event bus; file opens and edits older than the last core-prompt regeneration are replaced by a short notice pointing to the live FILE_VIEWER instead of repeating file contents.
file: `base_agent/src/agents/base_agent.py`
> Composes a 'view' on the event bus, adhering to context inheritance
> rules and tool calling interfaces to compose the assistant's context.
file: `base_agent/src/agents/base_agent.py`
> file_msg += f"<NOTICE>\nThe file was edited at this point, and your context window was consolidated since. If the file is still open, you should be able to see its content in the FILE_VIEWER at the top of your context.\n</NOTICE>\n</FILE>\n"

### 7. technique: Sub-agents declare what they inherit from the parent's context with flags (open files, core dialogue, event bus, workdir, logdir); the default passes logdir, workdir and open files but not the dialogue.
file: `base_agent/src/types/agent_types.py`
> class InheritanceFlags(Flag):
> """Flags controlling what to inherit from the parent context"""
file: `base_agent/src/types/agent_types.py`
> flags: InheritanceFlags = InheritanceFlags.LOGDIR | InheritanceFlags.WORKDIR | InheritanceFlags.OPEN_FILES
file: `base_agent/README.md`
> For example, imagine doing some exploratory work: the agent could call out to a sub agent that inherits all the context, and return a result, which allows all the exploring to be cut out from extending the context leaving just the result.

### 8. technique: Every benchmark trace is condensed by a cheap model into a 1-2 paragraph critique (given problem, answer and score) and archived, so the self-improving agent reads critiques instead of raw traces.
file: `runner.py`
> Please write a critical analysis of the agent's performance, taking into account both the solution process and the final outcome. Consider:
file: `runner.py`
> Keep your analysis concise (no more than 1-2 paragraphs max) but thorough.
file: `runner.py`
> model=Model.GEMINI_FLASH_2,

### 9. technique: The self-edit runs as a scripted reasoning structure: find failing past features, find working ones, propose one change that must pass a review committee, implement, test end to end, then record it as pending in a change log judged at the next iteration.
file: `base_agent/src/tools/reasoning_structures/meta_improvement.py`
> You MUST call the `meta_improvement_review_committee` with the proposed feature and iterate with it until there are no significant reviewer concerns.
file: `base_agent/src/tools/reasoning_structures/meta_improvement.py`
> contains a log entry for this agent improvement iteration with the effectiveness of this iterations's features as 'pending'.

### 10. idea: Good tools cover what autoregressive generation is bad at (writing diffs, counting, arithmetic, stepping a state machine), so hand that work to code.
file: `base_agent/README.md`
> - Good tools will patch a deficiency of LLM generation by handing off computational work to something that is better suited. Such deficiencies include left-to-right 'causal' autoregressive generation (which make it hard to write things like diffs), inability to count stuff or do arithmetic, inability to step through some finite state machine.

### 11. idea: When changing an agent, prefer the cheapest layer first: prompts, then tools, then reasoning structures, then agents, then the framework.
file: `base_agent/README.md`
> The hierarchy of simplicity from simplest to most involved when it comes to deciding what to work on is: prompts > tools > reasoning structures > agents > the framework itself.

### 12. instance: Prompt caching keeps long accumulated agent contexts affordable; the Anthropic provider sets a cache breakpoint on the system prompt and the last message of every call, and the docs argue against trimming context for cost. (unmeasured)
file: `base_agent/src/llm/providers/anthropic.py`
> anthropic_messages[-1]["content"][-1]["cache_control"] = {"type": "ephemeral"}
file: `base_agent/README.md`
> The upshot is that, unusually high token counts is normal for these agent systems, and you should not seek to cut this down too aggressively as an optimisation.
