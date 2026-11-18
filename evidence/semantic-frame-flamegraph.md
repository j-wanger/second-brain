---
name: Fold agent traces into flamegraphs with semantic frames
kind: technique
attached_to:
  - {to: profile-agent-budget-by-semantic-labels, as: technique}
---
To see where an agent's budget goes, map free-form prompts to short stable tags and fold traces into a flamegraph whose frames run task, skill, phase, action, object, weighted by tokens, time or operations.

## Sources
- sources/repos/eunomia-bpf__agentsight.md: docs/agentpprof.md; tagged prompts behave like function names, so repeated activities merge

## History
- 2026-11-17 b124: created from the AgentSight repo study
- 2026-11-17 f-b124: moved from judge-part-changes-by-whole-run to the new idea profile-agent-budget-by-semantic-labels (verifier b124, log 17257)
