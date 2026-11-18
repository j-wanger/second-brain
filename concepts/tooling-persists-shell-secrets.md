---
name: Tooling around an agent can write its shell's secrets to disk
aliases: [environment snapshot on disk, secrets at rest]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: agent-inherits-ambient-capabilities, type: overlaps, why: "shared: access the user's shell holds reaches beyond the session without anyone choosing it; differs: here the secret values themselves are written to disk, not a capability with no value in view"}
status: dropped
demoted_to: tooling-persists-shell-secrets
---
Tooling that queues or runs an agent's commands can copy the submitting shell's whole environment into its saved state, writing any token there to disk in plain text, where it outlives the session.

## Implementations
- notes/items/gh-nukesor-pueue.md: pueue add copies the whole client environment into the task, and Task.envs is serialized into state.json as plain text (read in code)

## History
- 2026-11-17 f-fix-b87: created (verifier fix-b87, log 13477): f-b85 dropped env-snapshot-persisted-tokens on a 'no idea covers secret values persisted to disk by tooling around an agent' store_gap, which PROCESS resolves as new; the finding restored as evidence+; placed in agent-oversteps-its-limits, the closest hub
- 2026-11-17 f-fix-b91: pueue line restated as what the tool does (verifier fix-b91, log 13936): the note's adoption verdict and credential ruling are project-specific and do not belong in this layer; statement unchanged
- 2026-11-18 c: demoted to finding tooling-persists-shell-secrets on agent-inherits-ambient-capabilities: 'pueue add copies the whole client environment' into plain-text state is one tool's mechanism, observed in code; it supports 'a long-lived daemon must not carry them across sessions'.
