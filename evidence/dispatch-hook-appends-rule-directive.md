---
name: Append a rule directive to every general-purpose dispatch
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Since general-purpose subagents do not receive the rules injected into the main session, a pre-tool hook on subagent dispatch appends a canonical line telling the subagent to read the shell-command rule; failures pass through.

## Sources
- sources/repos/nirecom__agents.md: hooks/subagent-dispatch-prompt.js, rules-injection.md (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
