---
name: Blame budget exhaustion by whose budget ran out
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Classify budget exhaustion by scope: a disclosed per-case call or token budget is the candidate's policy violation, a shared suite budget is infrastructure error. An agent that ran but made zero successful calls is a candidate failure.

## Sources
- sources/repos/VectorSpaceLab__AgentSWE.md: run_hidden.py; the shared-budget rule was added after a first probe hit a shared-suite budget edge

## History
- 2026-11-17 b108: created from the AgentSWE repo
- 2026-11-17 f-b108: moved from grader-surfaces-uncertainty to preregister-runs-keep-failures beside charge-harness-errors-to-harness (verifier b108, log 15389): the rule assigns blame between candidate and infrastructure, it does not mark a case unclear
