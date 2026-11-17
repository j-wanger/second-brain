---
name: "Use a disagreeing repaired variant as the test oracle"
kind: technique
attached_to:
  - {to: repaired-variants-as-differential-oracle, as: technique}
---
Ask the model to repair the program against the spec, drop variants failing the existing suite, keep inputs where some variant disagrees, and take the commonest disagreeing output as oracle, not a majority. A hint, not a grading oracle.

## Sources
- notes/items/arxiv-org-abs-2404-10304.md: Section 4.1 and 4.3, Algorithm 1

## History
- 2026-11-16 b55: created, from the TrickCatcher paper note
- 2026-11-16 f-fix-b59: moved from independent-verifier to the new repaired-variants-as-differential-oracle (verifier fix-b59, log 9672; verifier b55, log 8370)
