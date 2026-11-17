---
repo: invariantlabs-ai__invariant
url: https://github.com/invariantlabs-ai/invariant
commit: 2340fe2d9cd619f73d5b67fa05bf8a08c7cad515
studied: 2026-11-16
files_read: [README.md, invariant/analyzer/stdlib/invariant/README.md, invariant/analyzer/policy.py, invariant/analyzer/monitor.py, invariant/analyzer/runtime/input.py, invariant/analyzer/runtime/evaluation.py, invariant/analyzer/runtime/function_cache.py, invariant/analyzer/runtime/utils/prompt_injections.py, invariant/analyzer/runtime/utils/batching.py, invariant/analyzer/stdlib/invariant/detectors/prompt_injection.py, invariant/analyzer/language/optimizer.py]
---
Invariant Guardrails: a rule language and evaluator that checks agent traces (messages, tool calls, tool outputs) against declarative policies, deployed as an LLM/MCP proxy or called in code to block or flag agent actions.

## Items

### 1. idea: Guard agents with rules over the whole trace (which tool output preceded which tool call), not per-message filters, so multi-step attacks like inbox-read then external email can be blocked.
file: `README.md`
> raise "External email to unknown address" if:
>     # detect flows between tools
>     (call: ToolCall) -> (call2: ToolCall)
> 
>     # check if the first call obtains the user's inbox
>     call is tool:get_inbox

### 2. technique: The "->" flow operator is ordering, not taint tracking: every event gets edges from all earlier events in the same list, so any earlier output "flows" to any later call.
file: `invariant/analyzer/runtime/input.py`
>     For now, this constructs a sequential graph per top-level list in the input, or
>     for the input itself, if the input is a list.
file: `invariant/analyzer/runtime/input.py`
>         for i in value_list:
>             # if type(i) is not dict: continue
>             # flow from all messages to subsequent messages
>             self.edges.setdefault(id(i), set()).update(so_far)
>             so_far.add(id(i))

### 3. technique: Pending-action checking: the policy runs over past plus pending events but reports only violations whose matched variables include a pending event, so the guard judges the next action without re-raising old ones.
file: `invariant/analyzer/policy.py`
>         for model, error in exceptions:
>             has_pending = False
>             for val in model.variable_assignments.values():
>                 if (
>                     isinstance(val, Event)
>                     and val.metadata.get("trace_idx", -1) >= first_pending_idx
>                 ):
>                     has_pending = True
>             if has_pending:
>                 self.add_error_to_result(error, analysis_result)

### 4. technique: Tool calls are wrapped so the policy is checked before execution (call appended to trace) and again after (output appended), raising on any unhandled violation at either point.
file: `invariant/analyzer/monitor.py`
>         application_state = operation.pre()
>         analysis_result = self.analyze(Input(application_state))
>         # check for unhandled errors (i.e. errors that have no handler)
>         if len(analysis_result.errors) > 0:
>             raise UnhandledError(analysis_result.errors)
file: `invariant/analyzer/monitor.py`
>         application_state = operation.post(result)

### 5. technique: Prompt-injection detection is a DeBERTa classifier with default threshold 0.9, batched up to 16 texts or 0.1 s; the code itself warns the classifier is only a heuristic.
file: `invariant/analyzer/runtime/utils/prompt_injections.py`
>     Note that this is just a heuristic, and relying solely on the classifier is not sufficient to prevent the security vulnerabilities.
file: `invariant/analyzer/runtime/utils/prompt_injections.py`
>         super().__init__(max_batch_size=16, max_wait_time=0.1)
file: `invariant/analyzer/runtime/utils/prompt_injections.py`
>         self, texts: list[str], model: str = DEFAULT_PI_MODEL, threshold: float = 0.9
file: `invariant/analyzer/runtime/utils/prompt_injections.py`
> DEFAULT_PI_MODEL = "ProtectAI/deberta-v3-base-prompt-injection-v2"

### 6. technique: Keep guardrail cost down: expensive detector calls are memoized by function and arguments across policy runs, and an optional optimizer sorts rule conditions by estimated cost (prompt_injection costs 2.0) so cheap checks short-circuit first.
file: `invariant/analyzer/runtime/function_cache.py`
>     It is used to cache the results of function calls to avoid redundant computations
>     within a single policy execution and across multiple policy executions over time.
file: `invariant/analyzer/language/optimizer.py`
>         if node.name == "prompt_injection":
>             return 2.0
file: `invariant/analyzer/language/optimizer.py`
>     # sort policy statements bodies by cost, so short-circuiting is more likely to be effective
>     sorted_statements = sorted(raise_policy.body, key=lambda s: CostEstimator().visit(s))

### 7. instance: The Monitor reports each violation once across repeated checks so the host can handle or ignore it without duplicates (unmeasured).
file: `invariant/analyzer/monitor.py`
>     Across the lifetime of a Monitor, errors are reported in an accumulating manner. This means across all calls
>     to `check()`, an error relating to a specific part of the application state will only be reported once, even if
>     it persists in the application state. This allows the client to handle or ignore errors as they see fit, without
>     having to worry about duplicate error reports.
