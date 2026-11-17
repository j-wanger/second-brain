---
name: Blame budget exhaustion by whose budget ran out
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Classify budget exhaustion by scope: a disclosed per-case call or token budget is the candidate's policy violation, a shared suite budget is infrastructure error. An agent that ran but made zero successful calls is a candidate failure.

## Sources
- sources/repos/VectorSpaceLab__AgentSWE.md: run_hidden.py; the shared-budget rule was added after a first probe hit a shared-suite budget edge

## History
- 2026-11-17 b108: created from the AgentSWE repo
