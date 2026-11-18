---
name: Learn a route's usable context window from what it accepted and refused
kind: technique
attached_to:
  - {to: check-a-setting-by-its-effect, as: technique}
---
Plan each model route's usable input from observed behaviour: an accepted request only raises a lower bound, a refusal naming a number caps that limit until a larger later acceptance or a 24-hour expiry, and unnumbered errors add nothing.

## Sources
- sources/repos/razzant__ouroboros.md: ouroboros/context_window.py and docs/architecture/06-agent-core.md (unmeasured)

## History
- 2026-11-18 b151: created from the Ouroboros repo study
