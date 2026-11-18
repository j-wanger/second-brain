---
name: Word a security reviewer's instructions as a defect and its proof, never an attack
aliases: [no exploit code, provider refusal of security work]
kind: pattern
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
status: dropped
demoted_to: security-review-asks-for-proof-not-attack
---
Some model providers refuse work they classify as security. Write a security-review agent's instructions as naming the defect, the asset, the proof and the boundary, never as a request for an attack, so it keeps working.

## Implementations
- sources/repos/saphan-ai__proven.md: an evidence-first code reviewer's decision record tells its agents in plain words to name the defect, asset, proof and boundary and never ask for an attack, partly because some providers refuse security work (unmeasured, one source)

## History
- 2026-11-18 f-b154: created from the proven repo study (verifier b154 missed item, log 20469): the b154 resolver logged none with a store_gap saying no idea covers wording agent instructions so a provider's safety filter does not refuse legitimate security work, which makes the outcome new
- 2026-11-18 c: demoted to technique security-review-asks-for-proof-not-attack on scope-model-reviewer-to-narrow-checks: 'Some model providers refuse work they classify as security' makes it a provider workaround; naming 'the defect, the asset, the proof and the boundary' is a way to phrase a reviewer's 'narrow, named checks'.
