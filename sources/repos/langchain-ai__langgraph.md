---
repo: langchain-ai__langgraph
url: https://github.com/langchain-ai/langgraph
commit: 3c916d750575b22c464790e9774494d810ccd322
studied: 2026-11-16
files_read: [README.md, AGENTS.md, .github/THREAT_MODEL.md, examples/delta-channel-dump/README.md, libs/langgraph/langgraph/channels/delta.py, libs/langgraph/langgraph/_internal/_config.py, libs/langgraph/langgraph/_internal/_retry.py, libs/langgraph/langgraph/types.py, libs/langgraph/langgraph/pregel/main.py, libs/langgraph/langgraph/errors.py, libs/prebuilt/langgraph/prebuilt/tool_node.py, libs/prebuilt/langgraph/prebuilt/chat_agent_executor.py]
---
LangGraph is a low-level runtime for stateful agents and workflows: a Pregel-style graph engine with checkpointing, streaming, retries and interrupt/resume, plus maintenance-only prebuilt agent pieces (ToolNode, ReAct agent).

## Items

### 1. technique: Append-only state (e.g. message history) is checkpointed as deltas: blobs hold a sentinel and state is rebuilt by replaying writes, with a full snapshot every 100 updates or 5000 supersteps to bound replay.
file: `libs/langgraph/langgraph/channels/delta.py`
>     """Reducer channel that stores only a sentinel in checkpoint blobs and
>     reconstructs state by replaying ancestor writes through the reducer.
file: `libs/langgraph/langgraph/channels/delta.py`
>     Reducers must be deterministic and batching-invariant (associative across
>     folds): applying two consecutive write batches separately must produce the
>     same state as applying their concatenation once:
file: `libs/langgraph/langgraph/channels/delta.py`
>     `create_checkpoint` writes a full
>     `_DeltaSnapshot` blob when EITHER the update count reaches
>     `snapshot_frequency` OR the supersteps count reaches the system-wide
>     `DELTA_MAX_SUPERSTEPS_SINCE_SNAPSHOT` bound (default 5000), bounding
>     replay depth even for channels that stop receiving writes.
file: `libs/langgraph/langgraph/channels/delta.py`
>         snapshot_frequency: Every Nth update to this channel writes a snapshot
>             blob (default `100`). Must be a positive int.
file: `examples/delta-channel-dump/README.md`
> On the older runtime, `add_messages` does not understand the `EXT_DELTA_SNAPSHOT`
> msgpack ext code and silently returns an empty list for affected channels.

### 2. technique: Human-in-the-loop interrupt pauses a node via a checkpointed exception; on resume the whole node re-runs, resume values match interrupts by call order, and an optional schema validates the human's reply.
file: `libs/langgraph/langgraph/types.py`
>     A client resuming the graph must use the [`Command`][langgraph.types.Command]
>     primitive to specify a value for the interrupt and continue execution.
>     The graph resumes from the start of the node, **re-executing** all logic.
> 
>     If a node contains multiple `interrupt` calls, LangGraph matches resume values
>     to interrupts based on their order in the node. This list of resume values
>     is scoped to the specific task executing the node and is not shared across tasks.
file: `libs/langgraph/langgraph/types.py`
>         response_schema: Optional schema for the value expected on resume, surfaced
>             to clients so they can render a typed input form. Accepts a JSON Schema
>             `dict` (used as-is, resume values are not validated), or a Pydantic model
>             class, `TypedDict`, or dataclass, which are converted to JSON Schema for
>             clients and used to validate the resume value; the validated object is
>             what `interrupt` returns.
file: `libs/prebuilt/langgraph/prebuilt/tool_node.py`
>             # The model can't fix a resume value that doesn't match an interrupt's
>             # `response_schema`, so no `handle_tool_errors` setting handles it.
>             if is_invalid_resume(e):
>                 raise

### 3. technique: Tool errors the model can fix go back as tool messages with a fix-it instruction (unknown tool name lists valid tools; arg validation errors omit injected args); other tool exceptions raise by default.
file: `libs/prebuilt/langgraph/prebuilt/tool_node.py`
> INVALID_TOOL_NAME_ERROR_TEMPLATE = (
>     "Error: {requested_tool} is not a valid tool, try one of [{available_tools}]."
> )
> TOOL_CALL_ERROR_TEMPLATE = "Error: {error}\n Please fix your mistakes."
file: `libs/prebuilt/langgraph/prebuilt/tool_node.py`
>             filtered_errors: Optional list of filtered validation errors excluding
>                 injected arguments.
file: `libs/prebuilt/langgraph/prebuilt/tool_node.py`
> def _default_handle_tool_errors(e: Exception) -> str:
>     """Default error handler for tool errors.
> 
>     If the tool is a tool invocation error, return its message.
>     Otherwise, raise the error.
>     """
>     if isinstance(e, ToolInvocationError):
>         return e.message
>     raise e

### 4. technique: A pre-model hook can trim or summarize history for the LLM call alone by returning `llm_input_messages`, which feed the model without overwriting the stored `messages`.
file: `libs/prebuilt/langgraph/prebuilt/chat_agent_executor.py`
>         pre_model_hook: An optional node to add before the `agent` node (i.e., the node that calls the LLM).
>             Useful for managing long message histories (e.g., message trimming, summarization, etc.).
file: `libs/prebuilt/langgraph/prebuilt/chat_agent_executor.py`
>                     # If provided, will UPDATE the `messages` in the state
>                     "messages": [RemoveMessage(id=REMOVE_ALL_MESSAGES), ...],
>                     # If provided, will be used as the input to the LLM,
>                     # and will NOT UPDATE `messages` in the state
>                     "llm_input_messages": [...],

### 5. technique: The ReAct agent tracks remaining steps against the recursion limit and, when fewer than 2 remain with tool calls pending, ends with a fixed "need more steps" message instead of raising.
file: `libs/prebuilt/langgraph/prebuilt/chat_agent_executor.py`
>         remaining_steps = _get_state_value(state, "remaining_steps", None)
>         if remaining_steps is not None:
>             if remaining_steps < 1 and all_tools_return_direct:
>                 return True
>             elif remaining_steps < 2 and has_tool_calls:
>                 return True
file: `libs/prebuilt/langgraph/prebuilt/chat_agent_executor.py`
>                 If `remaining_steps` is less than 2 and tool calls are present in the response,
>                 the react agent will return a final AI Message with
>                 the content "Sorry, need more steps to process this request.".
>                 No `GraphRecusionError` will be raised in this case.

### 6. technique: Node retries default to 3 attempts with 0.5s initial interval, 2.0 backoff, jitter; the default predicate retries connection and 5xx errors but not programming errors like ValueError or TypeError.
file: `libs/langgraph/langgraph/types.py`
>     initial_interval: float = 0.5
>     """Amount of time that must elapse before the first retry occurs. In seconds."""
>     backoff_factor: float = 2.0
>     """Multiplier by which the interval increases after each retry."""
>     max_interval: float = 128.0
>     """Maximum amount of time that may elapse between retries. In seconds."""
>     max_attempts: int = 3
file: `libs/langgraph/langgraph/_internal/_retry.py`
>     if isinstance(exc, ConnectionError):
>         return True
>     if isinstance(exc, httpx.HTTPStatusError):
>         return 500 <= exc.response.status_code < 600
file: `libs/langgraph/langgraph/_internal/_retry.py`
>             ValueError,
>             TypeError,
>             ArithmeticError,

### 7. technique: Checkpoint durability is a per-run trade-off between safety and latency: persist before the next step, in parallel with it (default "async"), or only on exit.
file: `libs/langgraph/langgraph/types.py`
> - `'sync'`: Changes are persisted synchronously before the next step starts.
> - `'async'`: Changes are persisted asynchronously while the next step executes.
> - `'exit'`: Changes are persisted only when the graph exits.
file: `libs/langgraph/langgraph/pregel/main.py`
>             durability = config.get(CONF, {}).get(CONFIG_KEY_DURABILITY, "async")

### 8. instance: The project separates the agent runtime (execution, checkpointing, streaming, interrupt/resume) from the agent harness, freezing agent-level packages and allowing one way to do each thing (unmeasured).
file: `AGENTS.md`
> LangGraph is consolidating as the low-level runtime for agents and workflows:
> graph execution, checkpointing, streaming, and interrupt/resume. Critical
> production systems and agent harnesses run on it, so correctness and stability
> come first. It is moving away from being a friendly SDK for building agents
> directly; agent development belongs one layer up, on a harness — Deep Agents
file: `AGENTS.md`
> - Agent-level packages (`prebuilt`, `langgraph-supervisor`, `langgraph-swarm`,
>   `langgraph-cua`) are maintenance-only: fix bugs, don't add agent features.
