---
name: Label prompt sections by trust and flag injection phrases in external ones
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Assemble loop context in sections labelled trusted system data or external content, after a leading security notice; scan plugin output for injection phrases and control characters and prefix flagged content with an alert header.

## Sources
- sources/repos/Bande-a-Bonnot__Boucle-framework.md: src/runner/context.rs; unmeasured

## History
- 2026-11-17 b89: created from the Boucle repo note
