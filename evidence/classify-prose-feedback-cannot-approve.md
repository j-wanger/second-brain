---
name: A tool-free call classifies prose feedback; ambiguity never approves
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Before a repair turn, one tool-free, single-turn model call classifies prose review feedback as approved, changes required or uncertain. Positive wording alone does not approve; uncertain feedback gets a normal repair pass.

## Sources
- sources/repos/owainlewis__machinist.md: agent.py assessment call with tools disabled and max turns 1; the feedback is treated as untrusted data (unmeasured)

## History
- 2026-11-18 b148: created from the Machinist repo study
