---
name: A repair that needs a new mechanism blocks the candidate
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
If a defect cannot be closed without a new mechanism (a state file, protocol, snapshot or second runner), the candidate is blocked; the mechanism becomes a new task with a spec paragraph, one reviewer pass and its own pass.

## Sources
- sources/repos/smixs__code-quality.md: the acceptance runbook's no-design-change-in-a-repair rule (unmeasured)

## History
- 2026-11-18 f-b156: created (verifier b156, missed item): the runbook states this rule plainly, but b156 kept it only as a clause on a finding's Sources line, so no item carried the prescription
