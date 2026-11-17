---
name: Plan-execute gained more for weaker models
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
On a 60-task MCP-Atlas subset, plan-execute beat a single agent for every API model, more for weaker ones: GPT-5.4 65.4% to 69.5%, GLM-5.1 57.0% to 72.4%, MiniMax 52.0% to 68.5%.

## Sources
- sources/repos/Auto-CAP__AgentCAP.md: docs/FINDINGS.md; ANALYSIS.md gives other baselines for the same runs (GPT-5.4 69.1 to 70.7), and the run count behind its ± is not stated

## History
- 2026-11-17 b88: created from the AgentCAP repo
