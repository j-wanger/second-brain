---
name: Give an agent optimizer a keep-or-revert loop it cannot score itself
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
An autonomous-agent optimizer is given a keep-or-revert loop against its best candidate, told it cannot modify the evaluation script or server, and re-prompted in the same session while budget remains, stopping under $0.05 headroom.

## Sources
- sources/repos/gepa-ai__gepa.md: src/gepa/oa/engines/autoresearch.py; the no-edit rule is text, the budget is held by the eval server; unmeasured

## History
- 2026-11-17 b127: created from the GEPA repo study
