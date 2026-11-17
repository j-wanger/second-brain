---
name: Carry verification forward only with the reason it still applies
status: dropped
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
After a change, rerun the checks whose assumptions it touched or whose relevance is uncertain; carry other evidence forward with the intervening diff, the contract it proved and why that is unaffected, labelled inherited, not a fresh run.

## Sources
- sources/repos/HKUDS__nanobot.md: .agent/workflow.md, a maintainer workflow; unmeasured

## History
- 2026-11-17 b94: created from the nanobot repo note
- 2026-11-17 f-b94: dropped (verifier b94, log 13866): wrong kind; the item is an idea that contrasts with bind-check-to-hash, not a technique for it; restated as the idea carry-verification-across-changes
