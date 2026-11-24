---
name: Hide choices the model cannot use instead of blocking them
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Leave disabled or denied skills out of the catalog entirely rather than listing them and blocking at activation, and constrain the activation tool's name parameter to an enum of valid names, so the model neither wastes turns nor invents names.

## Sources
- sources/repos/agentskills__agentskills.md: Agent Skills client implementation guide (unmeasured)

## History
- 2026-11-17 b111: created from the Agent Skills repo study
- 2026-11-23 b180: Sources line from the tintinweb pi-subagents repo study (removal lens, note item 17); statement unchanged
- 2026-11-23 f-b180: verifier b180: tintinweb pi-subagents Sources line moved to hide-tools-when-feature-off; it concerns a tool parameter dropped when its feature is off, not skills listed and blocked at activation
