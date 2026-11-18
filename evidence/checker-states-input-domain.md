---
name: "A spec written from intent states its valid input domain"
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
State which inputs are valid as well as what the output must be. Checked on inputs it never allowed, an output-only oracle raises false alarms on correct code.

## Sources
- notes/items/arxiv-org-abs-2510-12702.md: NL2Contract prompts for preconditions plus postconditions in one contract function, so a verifier searching all inputs reports only valid inputs with wrong output

## History
- 2026-11-18 c: demoted from idea checker-states-input-domain: 'state which inputs are valid as well as what the output must be' is an extra condition on writing a spec or test from intent, the choice checker-sees-intent-not-code decides ('Give it intent and interface').
