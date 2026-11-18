---
name: Score only rows with a reward and no error
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Mark each result row score-eligible only when a reward exists and neither agent nor verifier errored; classify the rest by error-text markers as sandbox, timeout, communication or agent error.

## Sources
- sources/repos/benchflow-ai__skillsbench.md: skillsbench_agentbeats/worker.py and adapters.py; worker timeouts give non-eligible rows (unmeasured)

## History
- 2026-11-17 b116: created from the SkillsBench repo note
