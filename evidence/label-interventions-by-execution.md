---
name: Label an intervention's outcome by what executed, censor when ambiguous
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Label each automated intervention's outcome from execution results and later evidence, not from what was intended. Censor the label when attribution is ambiguous, such as overlapping interventions or the agent recovering on its own; lost evidence makes it inconclusive.

## Sources
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: atc_labeling.rs and atc_outcomes.rs; a release succeeded only if the released agent was dead

## History
- 2026-11-17 b92: created from the mcp_agent_mail_rust repo study
