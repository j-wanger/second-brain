---
name: Learn a route's usable context window from what it accepted and refused
kind: technique
attached_to:
  - {to: learn-provider-limits-from-responses, as: technique}
---
Plan each model route's usable input from observed behaviour: an accepted request only raises a lower bound, a refusal naming a number caps that limit until a larger later acceptance or a 24-hour expiry, and unnumbered errors add nothing.

## Sources
- sources/repos/razzant__ouroboros.md: ouroboros/context_window.py and docs/architecture/06-agent-core.md (unmeasured)

## History
- 2026-11-18 b151: created from the Ouroboros repo study
- 2026-11-18 f-b151: verifier b151 (log 20214): moved from check-a-setting-by-its-effect to the new idea learn-provider-limits-from-responses, since the b151 store_gap said no idea covered it; statement unchanged
