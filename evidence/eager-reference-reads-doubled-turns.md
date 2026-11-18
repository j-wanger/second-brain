---
name: A skill that sends the agent to read references first doubled turns
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
A skill pointing at three reference files read before any work starts made the plugin arm use roughly twice the turns of a bare agent on the same prompt.

## Sources
- sources/repos/trailofbits__skills.md: plugins/audit-context-building/README.md; no run count or model given

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
