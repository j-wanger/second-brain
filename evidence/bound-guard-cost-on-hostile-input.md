---
name: "A guard bounds its own cost on input an attacker shapes"
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
A guard working on input an attacker can shape bounds its own cost, with scans linear in input length, and pins the worst case in a test, since crafted input can stall the guard.

## Sources
- sources/repos/FailproofAI__failproofai.md: source of the quadratic-redaction-scan finding (evidence+); no separate instance

## History
- 2026-11-18 c: demoted from idea bound-guard-cost-on-hostile-input: Fails (4): 'scans linear in input length' with a pinned worst case is an implementation check on a guard whose placement and authority guard-the-boundary-out-of-reach decides ('runs before the action ... where the actor cannot skip').
