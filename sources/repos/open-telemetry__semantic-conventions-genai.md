---
repo: open-telemetry__semantic-conventions-genai
url: https://github.com/open-telemetry/semantic-conventions-genai
commit: 95aff9cdf605bbc7d7e8f7c4745a693bd0c4eea8
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/gen-ai/gen-ai-spans.md, docs/gen-ai/gen-ai-agent-spans.md, docs/gen-ai/gen-ai-token-metrics.md, docs/gen-ai/non-normative/token-metrics-design.md]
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
