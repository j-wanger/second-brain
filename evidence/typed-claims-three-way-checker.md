---
name: Type each model claim and dispatch it to a checker with a three-way verdict
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Express each model claim as a typed record (kind, parameters, dependencies) and dispatch it to one deterministic checker per kind, which returns verified, refuted or inconclusive with evidence.

## Sources
- notes/items/gh-2akouwu-reverify.md: reverify/verifier.py dispatch table; a refuted claim reports where the truth lies

## History
- 2026-11-16 b44: created from the reverify repo; inconclusive stays apart from verified and refuted
