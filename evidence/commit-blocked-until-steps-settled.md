---
name: Block commit until every required workflow step is settled
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Keep a per-session state machine of required steps (plan, tests, code, review, docs, approval), and have a hook block the commit until every one is settled; a script names the next step.

## Sources
- notes/items/gh-nirecom-agents.md: hooks/workflow-gate.js and bin/workflow/next-step; steps change state when the model prints a sentinel, approval sentinels go through the host's ask dialog

## History
- 2026-11-16 b37: created from nirecom agents
- 2026-11-18 b144: Sources line from the nirecom/agents repo
- 2026-11-18 f-b144: nirecom__agents line removed (verifier b144, log 19459): the b37 nirecom note line already cites hooks/workflow-gate.js; a paper and its own repo, or a second study of one repository, is not a second source
