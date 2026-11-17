---
name: The prompt carries only checked identifiers; external text stays in a data file
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
Write external text such as issue bodies only to a context file marked as data; the prompt gets only character-checked source, type, identifier and link. A fixed rule file alone picks agent, folder and access.

## Sources
- sources/repos/KKKKhazix__agent-autoloop.md: worker/contract.ts and protocol/validate.ts (unmeasured)

## History
- 2026-11-17 b97: created from the agent-autoloop repo study
