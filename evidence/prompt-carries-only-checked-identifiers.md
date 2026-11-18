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
- 2026-11-18 b149: Sources line from the pnpm repo study
- 2026-11-18 f-b149: verifier b149 (log 19930): pnpm__pnpm line moved to untrusted-input-cannot-choose-actions; pnpm writes no data file, checks no characters and has no rule file picking agent and access, so it supports only one clause of the technique; it is an instance of untrusted text limited to safe actions; statement unchanged
