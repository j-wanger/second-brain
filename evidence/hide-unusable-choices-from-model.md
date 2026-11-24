---
name: Hide choices the model cannot use instead of blocking them
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Leave disabled or denied skills out of the catalog entirely rather than listing them and blocking at activation, and constrain the activation tool's name parameter to an enum of valid names, so the model neither wastes turns nor invents names.

## Sources
- sources/repos/agentskills__agentskills.md: Agent Skills client implementation guide (unmeasured)
- sources/repos/tintinweb__pi-subagents.md: asking the model not to request worktree isolation was replaced by a setting that drops the parameter and its prose from the schema, since leftover prose taught it to pass the undeclared parameter (the case to avoid, unmeasured)

## History
- 2026-11-17 b111: created from the Agent Skills repo study
- 2026-11-23 b180: Sources line from the tintinweb pi-subagents repo study (removal lens, note item 17); statement unchanged
