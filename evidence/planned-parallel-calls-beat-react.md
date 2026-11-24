---
name: Planning function calls up front and running independent ones in parallel beat ReAct on latency, cost and accuracy
kind: finding
attached_to:
  - {to: agent-writes-programs-over-tools, as: evidence+}
---
Planning an agent's function calls up front and executing independent ones in parallel gave latency speedups of up to 3.7x, cost savings of up to 6.7x and accuracy gains of up to ~9% compared with ReAct.

## Sources
- sources/web/arxiv-2312-04511.md: LLMCompiler (Kim et al.); 'up to' figures over a range of benchmark tasks; gains depend on how many calls are independent; compared only with ReAct, so the gain credits both the up-front plan and the parallel execution

## History
- 2026-11-24 b183: created; evidence+ on agent-writes-programs-over-tools: the model emits a plan over several calls instead of one call per turn
