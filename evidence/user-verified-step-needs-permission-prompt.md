---
name: Subagents cannot mark workflow steps done
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
When workflow steps are marked done with sentinels, a hook blocks subagents from emitting any sentinel or advancing workflow state; only the main conversation marks steps.

## Sources
- sources/repos/nirecom__agents.md: hooks/block-subagent-sentinels.js (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
- 2026-11-18 f-b144: cut to the subagent sentinel block (verifier b144, log 19461): the user-verification sentinel behind an ask dialog is already held from this repository on commit-blocked-until-steps-settled
