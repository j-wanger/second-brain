---
name: Summarize raw tool output in a separate tool-less call, billed to the run
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Before raw tool output such as a profiler dump enters the agent's context, summarize it with a separate model call given no tools, so it cannot act, and add that call's cost to the run's budget.

## Sources
- sources/repos/MITIBM-FastCoder__PerfAgent.md: PerfAgent agent.py summarizes py-spy JSON; harness-run-profiler-beat-prompt measures the harness with this summary, not the summary alone

## History
- 2026-11-17 b98: created from the PerfAgent repo study
- 2026-11-18 f-b139: verifier b139 (log 19100): cmux Sources line moved to harness-scoped-child-agent; its transcript summaries feed UI tab titles, not an agent's context, and no cost is billed
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
