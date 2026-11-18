---
name: Summarize raw tool output in a separate tool-less call, billed to the run
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before raw tool output such as a profiler dump enters the agent's context, summarize it with a separate model call given no tools, so it cannot act, and add that call's cost to the run's budget.

## Sources
- sources/repos/MITIBM-FastCoder__PerfAgent.md: PerfAgent agent.py summarizes py-spy JSON; harness-run-profiler-beat-prompt measures the harness with this summary, not the summary alone
- sources/repos/manaflow-ai__cmux.md: tab-title summaries of untrusted agent transcripts run the agent CLI with tools, sessions, skills and context files disabled; agents without a verified tool-less mode are skipped (unmeasured)

## History
- 2026-11-17 b98: created from the PerfAgent repo study
