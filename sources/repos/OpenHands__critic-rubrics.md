---
repo: OpenHands__critic-rubrics
url: https://github.com/OpenHands/critic-rubrics
commit: 9f03ba41f4431191c5ce17e9ccfc80ccda73ee69
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/BATCH_ANNOTATE.md, critic_rubrics/prediction.py, critic_rubrics/rubrics/base.py, critic_rubrics/rubrics/trajectory/__init__.py, critic_rubrics/rubrics/trajectory/rubric_impl.py, critic_rubrics/rubrics/trajectory/trajectory.py, critic_rubrics/rubrics/trajectory/trajectory_with_user.py, critic_rubrics/rubrics/trajectory/converter.py]
---
LLM-as-judge library that annotates agent trajectories against typed rubrics via a forced function call, used to produce supervision for a rubric-trained critic model (paper "A Rubric-Supervised Critic from Sparse Real-World Outcomes").

## Items

### 1. technique: A rubric is compiled into one forced function-call tool where each feature becomes flattened typed fields (bool or enum label plus a rationale of at most 25 words), all marked required.
file: `critic_rubrics/rubrics/base.py`
>     required_all: bool = True
>     rationale_description: str = "Brief evidence/quote (<=25 words) explaining why."
file: `critic_rubrics/rubrics/base.py`
>         required = sorted(props.keys()) if self.required_all else []
file: `critic_rubrics/prediction.py`
>         return {
>             f"{field_name}_detected": {"type": "boolean", "description": field_description},
>             f"{field_name}_rationale": {"type": "string", "description": rationale_description},
>         }

### 2. technique: Before judging, a trajectory is flattened: tool calls rendered as text, tool results turned into user messages prefixed with the tool name, original system prompt and tool list wrapped in markers, and the last agent message tagged.
file: `critic_rubrics/rubrics/trajectory/converter.py`
>     - Prepend a synthetic system message (new_system_block + original system + tools description).
>     - Keep every message as-is, EXCEPT:
>         * assistant with tool_calls: append convert_tool_call_to_string(...) AFTER original content (prefix retained)
>         * tool role messages: convert to user, prefix with "EXECUTION RESULT of [name]:\n", keep original content
>         * tag last user with tag_last_user + annotation_instruction_message (append as extra text block)
>         * tag last assistant with tag_last_assistant (append as extra text block)

### 3. technique: The judge prompt uses a fixed failure taxonomy of agent behavioral issues (e.g. loop behavior, scope creep, insufficient testing) plus a split between external infrastructure failures and infrastructure faults the agent itself caused, with conservative evidence-required defaults.
file: `critic_rubrics/rubrics/trajectory/trajectory.py`
> INFRASTRUCTURE (EXTERNAL vs AGENT-CAUSED)
> - infrastructure_external_issue: Environment/platform limits outside agent control.
file: `critic_rubrics/rubrics/trajectory/trajectory.py`
> - Evidence Threshold: Mark TRUE only with specific evidence; prefer short quotes.
> - Conservative Defaults: When uncertain, mark FALSE and briefly explain why.
> - No speculation: Tie every flagged issue to observable behavior or quoted text.
file: `critic_rubrics/rubrics/trajectory/trajectory.py`
> - loop_behavior: Repeats the same failed action 3+ times without strategy change.

### 4. technique: When a user follow-up exists, a larger rubric is used that classifies follow-up timing (mid-conversation, post-completion, none) and the follow-up type with a mutual-exclusivity tie-break, turning user reactions into a sparse outcome signal.
file: `critic_rubrics/rubrics/trajectory/__init__.py`
> def get_trajectory_level_rubrics(has_user_follow_up: bool) -> AnnotateConversationRubric:
>     if has_user_follow_up:
>         return annotate_conversation_with_user_rubrics
>     return annotate_conversation_rubrics
file: `critic_rubrics/rubrics/trajectory/trajectory_with_user.py`
> MUTUAL-EXCLUSIVITY RULE (Core Follow-up Set)
> - By default, choose only one among: clarification_or_restatement, correction, direction_change, vcs_update_requests.
> - Co-tag only when the user message clearly contains distinct parts that independently satisfy multiple categories.

### 5. technique: Judge requests run at temperature 0.0 and are sent through a batch API, chunked by request count and bytes, to annotate large trace sets.
file: `critic_rubrics/rubrics/trajectory/rubric_impl.py`
>             tool_choice=self.tool_choice,
>             temperature=0.0,
file: `docs/BATCH_ANNOTATE.md`
>     max_requests=10_000,
