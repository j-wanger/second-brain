---
name: Have the agent see the set before a sweeping action
aliases: [render the intermediate state, missing look]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
relations:
  - {to: parallel-tasks-collide-in-shared-files, type: supports, why: "a sweep that is never shown is how one session's commit picks up another's files in a shared checkout"}
---
Before an agent acts on a set picked by a sweep, such as committing everything staged by one pattern, have it see that set first. A sweep chained with its action in one call acts on a set never rendered.

## Implementations
- sources/repos/tillmeier__claude-code-guardrails.md: docs/git-staging-safety.md names the root cause of a bad commit a missing look, not missing attribution: whether the list was seen (unmeasured)
- sources/repos/yunjeongiya__claude-code-workflow-kit.md: the pause command stages only files modified in this session, never a sweeping git add -A or git commit -a (unmeasured)

## History
- 2026-11-18 b159: created from the claude-code-guardrails repo study; no idea states that the agent must see a swept set before acting on it
- 2026-11-18 b165: Implementations line from the claude-code-workflow-kit repo study; statement unchanged
