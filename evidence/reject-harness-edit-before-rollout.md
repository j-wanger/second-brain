---
name: Reject a harness edit before any rollout if it breaks static rules
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Validate each proposed harness edit before running it and discard it whole on failure: always-on text over a per-executor cap (24_000 or 8_000 characters) fails, and so does any skill the always-on text never names.

## Sources
- sources/repos/google-research__harness2.md: core/tree.py; an unnamed skill is called dead weight since the agent will not know to invoke it; caps in substrate/opencode.py and codex.py; unmeasured

## History
- 2026-11-17 b129: created from the Harness2 repo study
