---
name: Deny the third consecutive grep and point to the better tool
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A pre-tool hook denies the 3rd consecutive grep or file read (the 4th of a mixed run) with a reminder to use symbol tools, resets the counter so the agent may continue, and denies at most once per 120 seconds.

## Sources
- sources/repos/oraios__serena.md: src/serena/hooks.py (unmeasured)

## History
- 2026-11-18 b147: created from the Serena repo study
