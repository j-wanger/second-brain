---
name: The prompt carries only checked identifiers; external text stays in a data file
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
Write external text such as issue bodies only to a context file marked as data; the prompt gets only character-checked source, type, identifier and link. A fixed rule file alone picks agent, folder and access.

## Sources
- sources/repos/KKKKhazix__agent-autoloop.md: worker/contract.ts and protocol/validate.ts (unmeasured)
- sources/repos/pnpm__pnpm.md: the triage workflow injects only GitHub-generated, non-freeform values; the agent fetches issue text itself and the skill limits it to read, label and comment

## History
- 2026-11-17 b97: created from the agent-autoloop repo study
- 2026-11-18 b149: Sources line from the pnpm repo study
