---
repo: temporalio__sdk-python
url: https://github.com/temporalio/sdk-python
commit: d488ff59ea1927cacf74c50e163435ac3518884f
studied: 2026-11-16
files_read: [AGENTS.md, temporalio/contrib/openai_agents/README.md, temporalio/contrib/deepagents/README.md, temporalio/contrib/langgraph/README.md, temporalio/contrib/strands/README.md, temporalio/contrib/google_adk_agents/README.md, temporalio/contrib/google_genai/README.md, temporalio/contrib/langsmith/README.md, temporalio/contrib/workflow_streams/README.md, temporalio/contrib/workflow_streams/_stream.py]
---
The Temporal Python SDK for durable workflows. Its agent-framework integrations (OpenAI Agents, LangGraph, Deep Agents, Strands, Google ADK) have moved to separate packages and are only migration stubs here; what remains agent-relevant is a durable event stream for reporting a long-running agent's progress, plus the repo's own coding-agent instructions.

## Items

### 1. technique: a long-running agent workflow publishes progress to a durable, offset-addressed log in workflow state; publish batches are deduplicated by (publisher_id, sequence), and subscribers long-poll by offset
file: `temporalio/contrib/workflow_streams/README.md`
> **Workflow Streams** is a Temporal Python SDK contrib library that gives a
> Workflow a durable, offset-addressed event channel for keeping outside
> observers updated on the progress of the Workflow and its Activities.
> Typical uses include driving a UI for a long-running AI agent, surfacing
file: `temporalio/contrib/workflow_streams/_stream.py`
>         Deduplicates using (publisher_id, sequence). If publisher_id is
>         set and the sequence is <= the last seen sequence for that
>         publisher, the entire batch is dropped as a duplicate. Batches
>         are atomic: the dedup decision applies to the whole batch, not
>         individual items.

### 2. technique: when the agent workflow continues-as-new, stream log and dedup state are carried over, dropping dedup state for publishers idle longer than a TTL (default 15 minutes, 900 s)
file: `temporalio/contrib/workflow_streams/_stream.py`
>     def get_state(
>         self, *, publisher_ttl: timedelta = timedelta(seconds=900)
file: `temporalio/contrib/workflow_streams/_stream.py`
>                 dedup state is dropped. Default 15 minutes.

### 3. instance: the repo's agent instruction file steers coding agents to targeted tests while iterating, quiet logs, and why-not-what comments, and away from broad refactors (unmeasured)
file: `AGENTS.md`
> * Use targeted tests while iterating. `poe test -s -k <pattern>` is preferred for
>   a small behavioral change; run broader tests only when the change affects
>   shared behavior.
file: `AGENTS.md`
> * Avoid broad refactors, style churn, or unrelated cleanups in behavior changes.
