---
name: A delegation may keep or reduce authority, never raise it
kind: technique
attached_to:
  - {to: delegation-never-raises-authority, as: technique}
---
Check each delegation in code: a child may keep or reduce the parent's scope, risk level, side-effect ceiling and expiry but never increase them, and its re-delegation depth must be at least one lower.

## Sources
- sources/repos/Agile-V__agile_v_skills.md: docs/agile-v-runtime/05_AGENT_TOOL_AND_DELEGATION_CONTRACT.md and contracts/semantics.py (DELEGATION_DEPTH_EXCEEDED); read in code, unmeasured
- sources/repos/eous__turnstone-memory.md: a harness hypothesis document has authority attenuate monotonically down a sub-agent tree; a parent answers only from grants it holds, else routes to the root (unmeasured)

## History
- 2026-11-17 b87: created from the Agile V skills repo note
- 2026-11-17 f-b87: verifier b87 (log 13079): moved from limits-outside-the-agent (budgets and stop switches) to the new idea delegation-never-raises-authority
- 2026-11-17 f-b123: Sources line from the turnstone-memory repo study (verifier b123 missed item; it had been folded into authorize-tool-calls-as-a-set)
