---
name: "Programmatic tool calling reported 24% fewer input tokens"
kind: finding
attached_to:
  - {to: agent-writes-programs-over-tools, as: evidence+}
---
Running chained tool calls from code so only the filtered result enters context is reported to use 24% fewer input tokens on agentic search benchmarks, with a higher score.

## Sources
- sources/repos/anthropics__skills.md: cost-optimization.md; second-hand figure from the feature's documentation; benchmarks and models not named

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
