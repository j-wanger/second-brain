---
name: Record unmeasured cases with an attribution and count them all
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Separate bad agent work from no measurement: each unmeasured case records phase, kind and attribution (harness or agent); a timeout counts as agent unless shown independent of agent work, mixed attribution resolves to agent, and the coverage gate counts all.

## Sources
- notes/items/gh-fullsend-ai-agent-eval-harness.md: specs/016-unmeasured-cases, proposed, not shipped
- sources/repos/fullsend-ai__agent-eval-harness.md: specs/016-unmeasured-cases; scoring a broken harness as 0.0 poisons RL rewards, while dropping a sample would let an agent escape by suppressing evidence

## History
- 2026-11-16 b45: created from the agent-eval-harness study
- 2026-11-16 f-b45: the source's exception kept in the statement (verifier b45, log 6586): a timeout counts as agent unless shown independent of agent work
- 2026-11-17 b126: Sources line added from the agent-eval-harness repo study
