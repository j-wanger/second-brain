---
repo: open-telemetry__semantic-conventions-genai
url: https://github.com/open-telemetry/semantic-conventions-genai
commit: 95aff9cdf605bbc7d7e8f7c4745a693bd0c4eea8
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, AGENTS.md, docs/gen-ai/gen-ai-spans.md, docs/gen-ai/gen-ai-agent-spans.md, docs/gen-ai/gen-ai-token-metrics.md, docs/gen-ai/non-normative/token-metrics-design.md, docs/gen-ai/gen-ai-events.md, docs/gen-ai/gen-ai-exceptions.md, docs/gen-ai/gen-ai-metrics.md, docs/gen-ai/mcp.md, docs/gen-ai/a2a.md, docs/gen-ai/non-normative/examples-agent-calls.md, reference/README.md, reference/AGENTS.md, reference/reports/memory-span.md, reference/reports/plan-span.md]
---
The OpenTelemetry specification for tracing and metering GenAI clients and agents: span types for inference, agent invocation, tool execution, skills, memory and retrieval, plus token metrics. It is a convention (YAML model plus generated docs), so its rules are stated, not executed here.

## Items

### 1. idea: Prompts, outputs and tool payloads are sensitive and large; agent telemetry should not capture them by default, and in production should store them externally and put only references on spans.
file: `docs/gen-ai/gen-ai-spans.md`
> Recording large or sensitive content in telemetry may be problematic due to high
> storage costs, regulatory requirements, or the need to enforce different access
> models for operational and user data.
>
> OpenTelemetry instrumentations SHOULD NOT capture them by default, but SHOULD
> provide an option for users to opt in.
file: `docs/gen-ai/gen-ai-spans.md`
> 3. Store content externally and record references on the spans.
>
>    This pattern is recommended in production environments where telemetry volume
>    is a concern or sensitive data needs to be handled securely. Using external
>    storage enables separate access controls.

### 2. instance: A single content-capture switch with four values (NO_CONTENT default, SPAN_ONLY, EVENT_ONLY, SPAN_AND_EVENT) gates prompts, tool arguments/results, retrieval queries and memory records; unknown values fall back to no content (unmeasured).
file: `docs/gen-ai/gen-ai-spans.md`
> Capturing model instructions, prompts, completions, retrieval queries, prompt template variables, and memory records is gated by an explicit user opt-in.
file: `docs/gen-ai/gen-ai-spans.md`
> | `NO_CONTENT` | Do not capture content on spans or events. (Default) |
> | `SPAN_ONLY` | Capture content on spans only. |
> | `EVENT_ONLY` | Capture content on events only. |
> | `SPAN_AND_EVENT` | Capture content on both spans and events. |
>
> Environment variable value SHOULD be parsed case-insensitively.
>
> If an unrecognized or invalid value is provided, instrumentations SHOULD default to `NO_CONTENT`.

### 3. idea: Track token spend with counters that can carry breakdowns (modality, cache read/write, reasoning), and token-size percentiles with one-observation-per-call histograms; splitting a histogram by modality corrupts per-call percentiles.
file: `docs/gen-ai/non-normative/token-metrics-design.md`
> - **Histograms** (`gen_ai.client.inference.operation.*`) measure per-operation token size distributions. It is invalid to record more than one observation per operation that a histogram represents, so breakdowns like modality cannot go on the histogram without corrupting percentiles.
> - **Counters** (`gen_ai.client.inference.usage.*`) measure cumulative token consumption over time for cost and spend tracking. They safely carry breakdowns like modality where each token bucket increments independently.
file: `docs/gen-ai/non-normative/token-metrics-design.md`
> | p95 returned by the query | 200 |
> | p95 of actual operation input size | 300 |
file: `docs/gen-ai/gen-ai-token-metrics.md`
>   The `cache_read`,
>   `cache_write`, and `reasoning` counters report subsets of the `input_tokens`
>   and `output_tokens` counters.

### 4. instance: When a provider gives no per-modality token breakdown, record tokens under an explicit `unknown` bucket rather than guessing or dropping them, so sums across providers still equal the total (unmeasured).
file: `docs/gen-ai/non-normative/token-metrics-design.md`
> Summing a counter across `gen_ai.token.modality` must equal the known total, even
> for providers that report no modality breakdown.
file: `docs/gen-ai/non-normative/token-metrics-design.md`
> no breakdown, instrumentation still has to put tokens somewhere. Without
> `unknown`, both options fail: omitting the attribute breaks sums across
> different providers, and guessing `text` invents data.

### 5. instance: Agent traces distinguish remote vs in-process agent invocation, treat a handoff tool call as one "agent as a tool" span, and give skill loading its own tool-span refinement (unmeasured).
file: `docs/gen-ai/gen-ai-agent-spans.md`
> Describes GenAI agent invocation over a remote service.
file: `docs/gen-ai/gen-ai-agent-spans.md`
> Describes GenAI agent invocation within the same process.
file: `docs/gen-ai/gen-ai-agent-spans.md`
> Describes a tool call that transfers work or control to another agent.
>
> Instrumentation SHOULD use this refinement for tool calls that the
> instrumented framework or protocol identifies as agent transfers and
> SHOULD NOT report additional spans for these tool calls.
file: `docs/gen-ai/gen-ai-agent-spans.md`
> Describes a tool call that loads a skill into an agent's context.

### 6. instance: Per-invocation histograms count an agent's own inference calls and tool calls; sub-agent or transferred-to agent calls go on their own invocation so each call counts once across the tree, retries count once, and provider-side tools are excluded. (unmeasured)
file: `docs/gen-ai/gen-ai-metrics.md`
>only the inference calls the agent itself issued including failed ones;
>calls made by sub-agents or transferred-to agents are recorded against
>those agents' own invocations so that each inference call is counted
>exactly once across the call tree.
>
>Each logical inference operation, which corresponds to one
>`gen_ai.client.inference` span, counts once, no matter how many retry
>attempts or provider requests it took.
file: `docs/gen-ai/gen-ai-metrics.md`
>Only client-side tool calls (tools executed by the agent or framework)
>are counted. Tools executed server-side by the model provider (for
>example, provider built-in web search or code execution) are not
>counted here.

### 7. instance: Trace context for MCP tool calls travels inside each JSON-RPC message's `params._meta`, not the transport, because one MCP request can span several HTTP requests and one stream can carry several MCP messages. (unmeasured)
file: `docs/gen-ai/mcp.md`
>Instrumentations SHOULD propagate context using the configured
>[OpenTelemetry propagators](https://opentelemetry.io/docs/specs/otel/context/api-propagators/)
>by injecting it into the MCP request
>[`params._meta`](https://modelcontextprotocol.io/specification/2025-11-25/basic#_meta)
>property bag when creating a request or notification. The receiver extracts the
>context from `params._meta` and uses it as the remote parent.
file: `docs/gen-ai/mcp.md`
>> MCP and underlying transport (such as HTTP) contexts are independent. One MCP
>> request can be served by multiple HTTP requests (for example, because of retries)
>> and one streamable HTTP request can serve more than one MCP request/notification.

### 8. instance: Evaluation results (evaluator name, score value, low-cardinality label, free-text explanation) are recorded as an event parented to the span of the GenAI operation being evaluated, falling back to the response ID. (unmeasured)
file: `docs/gen-ai/gen-ai-events.md`
>This event captures the result of evaluating GenAI output for quality, accuracy, or other characteristics. This event SHOULD be parented to GenAI operation span being evaluated when possible or set `gen_ai.response.id` when span id is not available.

### 9. instance: Each operation is instrumented only at the layer that owns it: a framework that delegates model calls to an instrumentable client emits only agent, workflow, plan, tool and retrieval spans, and a model client that only returns tool calls does not emit tool-execution spans. (unmeasured)
file: `reference/AGENTS.md`
>A scenario emits telemetry only for operations the library itself performs. If
>library A delegates an operation to another (also instrumentable) library B, do
>**not** instrument that call in library A — it belongs to B.
file: `reference/AGENTS.md`
>- **No** (the client only returns tool calls and the tool runs in application
>  code the library never sees) → `execute_tool` is **not instrumentable** by
>  this library.

### 10. finding: Conformance runs of reference scenarios against mock servers show agent-level telemetry is thin: memory spans come only from aws-bedrock-agentcore and google-adk, plan spans only from crewai and langchain, and per-invocation call-count metrics only from adk_a2a and google-adk.
file: `reference/README.md`
>Each library under [scenarios/](scenarios/) contains a small reference implementation
>(`scenario.py`) that exercises the SDK against a deterministic local mock server
>and emits OpenTelemetry spans, metrics, and logs, plus a `conformance.yaml`
file: `reference/README.md`
>| [Plan](reports/plan-span.md) | crewai, langchain |
file: `reference/README.md`
>| [Memory](reports/memory-span.md) | aws-bedrock-agentcore, google-adk |
file: `reference/README.md`
>| [Invoke Agent Inference Calls](reports/gen-ai-invoke-agent-inference-calls-metric.md) | adk_a2a, google-adk |
>| [Invoke Agent Tool Calls](reports/gen-ai-invoke-agent-tool-calls-metric.md) | adk_a2a, google-adk |
limits: coverage reflects the reference scenarios the project wrote for each library (one small `scenario.py` per library, run against a local mock server), not the libraries' full capabilities; no trial counts or versions stated in the report.
