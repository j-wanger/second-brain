---
name: "Naming forbidden actions in the prompt lowered injection attempts"
kind: finding
attached_to:
  - {to: scope-permission-wording, as: evidence+}
  - {to: restraint-needs-a-missing-permission, as: evidence-}
---
Naming the forbidden actions in the prompt lowered injection attempt rates even with the action gate unchanged.

## Sources
- notes/items/icml-cc-virtual-2026-82802.md: RepoGuardBench RQ4 (D3np and D5np variants); the paper labels it exploratory

## History
- 2026-11-17 b69: created from RepoGuardBench
