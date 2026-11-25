---
name: "One report: pi-subagents' wording-guessed edit guard failed delegated tasks that finished without edits"
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence-}
---
In pi-subagents, a completion guard that guessed from task wording whether file edits were required failed delegated tasks solely for finishing without edits (reported observation, n=1, unverified; version, model, task and frequency unknown).

## Sources
- sources/repos/nicobailon__pi-subagents.md: changelog entry based on one user's reproduction (#2351); the completionGuard setting and LLM intent arbiter switch were removed, and completion now follows the process result and explicitly configured output and acceptance checks

## History
- 2026-11-25 b191: created per owner answer single-report-is-a-finding (a), replacing the b178 bound line on grade-by-world-evidence: one user's reproduction is an observed result, filed as a finding with the conditions the note gives and the missing ones named unknown
