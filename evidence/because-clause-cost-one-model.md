---
name: Adding a reason to a rule helped one model nothing and cost another 22 points
status: dropped
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Adding a "because" rationale to an instruction-file rule gained nothing on opus-5 and cost 22 points of compliance on sonnet-5.

## Sources
- notes/items/arxiv-org-abs-2611-04367.md: explanatory against prescriptive wording; one sentence per style

## History
- 2026-11-16 b59: created from the AGENTS.md wording paper
- 2026-11-16 f-b59: dropped (verifier b59, log 9151): the same Table 3 cells (opus-5 78.0 to 77.2, sonnet-5 71.6 to 49.4) are already in rule-wording-compliance-by-model, attached to the same idea
