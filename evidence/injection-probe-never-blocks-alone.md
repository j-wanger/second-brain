---
name: An injection probe only withdraws overrides, never blocks alone
kind: technique
attached_to:
  - {to: judgment-only-narrows-the-guard, as: technique}
---
An injection probe never blocks on its own, since a detector that could deny lets an attacker block any command; it only withdraws user-consent overrides and turns an independently flagged call into a block.

## Sources
- sources/repos/FailproofAI__failproofai.md: policies.ts; unmeasured

## History
- 2026-11-17 b93: created from the failproofai repo study
