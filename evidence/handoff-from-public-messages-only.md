---
name: Build handoffs only from public messages
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Synthesize a session handoff only from public messages, excluding reasoning, tool payloads and injected context, ask it to separate claims from verified findings, then mask common credential forms by regex.

## Sources
- sources/repos/basicmachines-co__basic-memory.md: integrations/tau DESIGN.md, continuity.py and privacy.py; the filter is not a general secret detector (unmeasured)

## History
- 2026-11-17 b116: created from the Basic Memory repo note
