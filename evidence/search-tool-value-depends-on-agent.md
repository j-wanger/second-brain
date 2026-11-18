---
name: A search tool's gain depended on the agent's own search
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
The same code-search tool added +0.04 to +0.09 for one coding agent but +0.02 for another whose native search already covered most uses, except a cross-file security task where it rose 0.29 to 0.64.

## Sources
- sources/repos/sourcegraph__CodeScaleBench.md: MCP_COMPARISON_REPORT.md; one model, 3 trials, the second agent on 15 of 20 tasks; the first agent's baseline is another search tool, not none; without one outlier task the second agent's native search led

## History
- 2026-11-18 b157: created from the CodeScaleBench repo study
