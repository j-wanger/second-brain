---
name: "Word a security reviewer's instructions as a defect and its proof, never an attack"
kind: technique
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: technique}
---
Some model providers refuse work they classify as security. Write a security-review agent's instructions as naming the defect, the asset, the proof and the boundary, never as a request for an attack, so it keeps working.

## Sources
- sources/repos/saphan-ai__proven.md: an evidence-first code reviewer's decision record tells its agents in plain words to name the defect, asset, proof and boundary and never ask for an attack, partly because some providers refuse security work (unmeasured, one source)

## History
- 2026-11-18 c: demoted from idea security-review-asks-for-proof-not-attack: 'Some model providers refuse work they classify as security' makes it a provider workaround; naming 'the defect, the asset, the proof and the boundary' is a way to phrase a reviewer's 'narrow, named checks'.
