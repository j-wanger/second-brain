---
name: "Every model call is ledgered and the run aborts at a dollar cap"
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Append every model call to a spend ledger, and abort the run with a named error once cumulative spend would cross a USD cap (default 30.0).

## Sources
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: knowledge_triage/spend.py; unmeasured

## History
- 2026-11-18 b154: created from the knowledge-triage repo study
