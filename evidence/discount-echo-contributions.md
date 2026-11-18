---
name: Discount a contribution that restates its parent
kind: technique
attached_to:
  - {to: discount-restated-contributions, as: technique}
---
Flag a new contribution whose word-level Jaccard similarity to its parent is at least 0.8 as an echo and multiply its reward by 0.3; block exact duplicates among siblings by content hash.

## Sources
- sources/repos/tianzizhiming-svg__agentbridge.md: aitrap/app/services/action_validator.py (unmeasured)

## History
- 2026-11-18 b159: created from the agentbridge repo study
- 2026-11-18 f-b159: verifier b159 (log 21233): re-attached from close-easier-paths-to-the-goal (eval environments) to the new idea discount-restated-contributions, which the b159 store_gap said no idea covered
