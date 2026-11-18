---
name: A spec written from intent states its valid input domain
aliases: [preconditions with postconditions, domain-first specs, contracts not postconditions]
kind: principle
parent: independent-verifier
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: measure-checker-on-a-panel, type: supports, why: "a checker without a domain fails valid alternatives, which the accept side of the panel exposes"}
  - {to: checker-sees-intent-not-code, type: borrows_from, why: "both write the checker from intent alone; this one adds stating which inputs the intent allows"}
status: dropped
demoted_to: checker-states-input-domain
---
Applied to writing a spec or test from intent: state which inputs are valid as well as what the output must be. Checked on inputs it never allowed, an output-only oracle raises false alarms on correct code.

## Implementations
- notes/items/arxiv-org-abs-2510-12702.md: NL2Contract prompts for preconditions plus postconditions in one contract function, so a verifier searching all inputs reports only valid inputs with wrong output

## History
- 2026-11-16 b55: created from the NL2Contract paper note as a child of independent-verifier; no idea said a checker must state its input domain
- 2026-11-18 c: demoted to technique checker-states-input-domain on checker-sees-intent-not-code: 'state which inputs are valid as well as what the output must be' is an extra condition on writing a spec or test from intent, the choice checker-sees-intent-not-code decides ('Give it intent and interface').
